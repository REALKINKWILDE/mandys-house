/**
 * PostCSS runs once, after Jekyll has written `_site`, so the CSS that ships
 * is the source stylesheet plus whatever vendor prefixes the browserslist
 * targets still need. Nothing here transforms the source file.
 *
 * @type {import('postcss-load-config').Config}
 */
const config = {
  plugins: {
    autoprefixer: {},
  },
};

module.exports = config;
