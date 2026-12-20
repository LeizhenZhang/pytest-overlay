# Troubleshooting

## A selected module is already loaded

Install the overlay before importing the selected modules, then use a fresh Python process.

## The checkout path does not match

overlay-root is the directory containing the top-level Python package, such as a checkout src directory.

## A Python/binary API mismatch remains

Match the checkout APIs to the installed extension version before interpreting failures.

For a reproducible issue, include the installed version, relevant options, expected behavior and a small synthetic input.
