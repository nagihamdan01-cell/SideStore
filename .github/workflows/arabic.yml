name: Arabic IPA
on: workflow_dispatch
jobs:
  build:
    runs-on: xcode-27
    steps:
      - uses: actions/checkout@v4
        with:
          submodules: recursive
          fetch-depth: 0
      - run: brew install ldid xcbeautify
      - uses: maxim-lobanov/setup-xcode@v1.6.0
        with:
          xcode-version: "27.2"
      - run: python3 arabize/apply_ar.py
      - run: python3 scripts/ci/workflow.py build
      - uses: actions/upload-artifact@v4
        with:
          name: SideStore-ar.ipa
          path: SideStore.ipa
