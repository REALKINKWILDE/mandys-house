// Generates the art-directed variants used by `_includes/picture.html`.
//
// For every `foo.jpg` in the directory this writes:
//   foo-mobile.jpg       centred 3:4 crop at 800px wide (light)
//   foo-dark.jpg         full frame, cool-desaturated dark treatment
//   foo-mobile-dark.jpg  the same crop of the dark treatment
//
// The originals are left untouched and act as the desktop light image and as
// the `<img>` fallback. Run with:
//
//   swift _build/make_image_variants.swift assets/images/lifestyle

import CoreImage
import CoreImage.CIFilterBuiltins
import Foundation
import ImageIO
import UniformTypeIdentifiers

let context = CIContext(options: [.workingColorSpace: NSNull(), .outputColorSpace: NSNull()])
let colourSpace = CGColorSpace(name: CGColorSpace.sRGB)!

/// A cool, desaturated grade so the dark theme reads as a different
/// photograph rather than a dimmed copy of the light one.
func darkGrade(_ image: CIImage) -> CIImage {
    let controls = CIFilter.colorControls()
    controls.inputImage = image
    controls.saturation = 0.22
    controls.brightness = -0.10
    controls.contrast = 1.12

    var out = (controls.outputImage ?? image).cropped(to: image.extent)

    let matrix = CIFilter.colorMatrix()
    matrix.inputImage = out
    matrix.rVector = CIVector(x: 0.82, y: 0, z: 0, w: 0)
    matrix.gVector = CIVector(x: 0, y: 0.92, z: 0, w: 0)
    matrix.bVector = CIVector(x: 0, y: 0, z: 1.22, w: 0)
    matrix.aVector = CIVector(x: 0, y: 0, z: 0, w: 1)
    out = (matrix.outputImage ?? out).cropped(to: image.extent)

    let vignette = CIFilter.vignette()
    vignette.inputImage = out
    vignette.intensity = 0.55
    vignette.radius = 2.0
    out = (vignette.outputImage ?? out).cropped(to: image.extent)

    return out
}

/// Centre crop to 3:4, which is what the mobile frames want.
func cropToThreeFourths(_ image: CIImage) -> CIImage {
    let extent = image.extent
    let target = 3.0 / 4.0
    var width = extent.width
    var height = extent.height
    if width / height > target {
        width = height * target
    } else {
        height = width / target
    }
    let rect = CGRect(
        x: extent.midX - width / 2,
        y: extent.midY - height / 2,
        width: width,
        height: height
    ).integral
    return image
        .cropped(to: rect)
        .transformed(by: CGAffineTransform(translationX: -rect.origin.x, y: -rect.origin.y))
}

func scaled(_ image: CIImage, toWidth width: CGFloat) -> CIImage {
    let factor = width / image.extent.width
    return image
        .transformed(by: CGAffineTransform(scaleX: factor, y: factor))
        .cropped(to: CGRect(
            x: 0,
            y: 0,
            width: image.extent.width * factor,
            height: image.extent.height * factor
        ))
}

func write(_ image: CIImage, to url: URL, quality: CGFloat = 0.82) {
    guard let destination = CGImageDestinationCreateWithURL(
        url as CFURL,
        UTType.jpeg.identifier as CFString,
        1,
        nil
    ) else {
        FileHandle.standardError.write("cannot write \(url.path)\n".data(using: .utf8)!)
        return
    }
    let options: [CFString: Any] = [
        kCGImageDestinationLossyCompressionQuality: quality,
        kCGImagePropertyColorModel: kCGImagePropertyColorModelRGB,
    ]
    guard let cgImage = context.createCGImage(
        image,
        from: image.extent,
        format: .RGBA8,
        colorSpace: colourSpace
    ) else {
        FileHandle.standardError.write("cannot render \(url.path)\n".data(using: .utf8)!)
        return
    }
    CGImageDestinationAddImage(destination, cgImage, options as CFDictionary)
    if !CGImageDestinationFinalize(destination) {
        FileHandle.standardError.write("cannot finalise \(url.path)\n".data(using: .utf8)!)
    }
}

// ── main ────────────────────────────────────────────────────────────────────

let arguments = CommandLine.arguments
guard arguments.count > 1 else {
    FileHandle.standardError.write("usage: swift make_image_variants.swift <dir>\n".data(using: .utf8)!)
    exit(1)
}

let directory = URL(fileURLWithPath: arguments[1], isDirectory: true)
let files = (try? FileManager.default.contentsOfDirectory(
    at: directory,
    includingPropertiesForKeys: nil
))?
    .filter { $0.pathExtension.lowercased() == "jpg" }
    .filter { !$0.deletingPathExtension().lastPathComponent.hasSuffix("-mobile") }
    .filter { !$0.deletingPathExtension().lastPathComponent.hasSuffix("-dark") }
    .sorted { $0.lastPathComponent < $1.lastPathComponent } ?? []

for file in files {
    let stem = file.deletingPathExtension().lastPathComponent
    guard let source = CIImage(contentsOf: file, options: [.applyOrientationProperty: true]) else {
        FileHandle.standardError.write("skipping \(file.lastPathComponent)\n".data(using: .utf8)!)
        continue
    }
    let normalised = source.cropped(to: source.extent)
        .transformed(by: CGAffineTransform(translationX: -source.extent.origin.x,
                                           y: -source.extent.origin.y))
    let darkImage = darkGrade(normalised)

    write(scaled(cropToThreeFourths(normalised), toWidth: 760),
          to: directory.appendingPathComponent("\(stem)-mobile.jpg"), quality: 0.7)
    write(darkImage, to: directory.appendingPathComponent("\(stem)-dark.jpg"), quality: 0.78)
    write(scaled(cropToThreeFourths(darkImage), toWidth: 760),
          to: directory.appendingPathComponent("\(stem)-mobile-dark.jpg"), quality: 0.7)

    print("\(stem): mobile, dark, mobile-dark")
}
