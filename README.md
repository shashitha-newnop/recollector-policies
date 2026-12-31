# Recollector public support and policies

Static English, Korean (`ko`), Simplified Chinese (`zh`), and Japanese (`ja`)
pages for the Recollector app, branded as RECOLLECTOR. No accounts,
backend form endpoint, third-party tracking, or external fonts are needed by
this site. Language buttons work without JavaScript; a small optional script
preserves the current section when switching languages.

## Languages and editing

English pages retain their existing URLs. Translated pages use the same filenames
under `ko/`, `zh/`, and `ja/`. Every page links to the corresponding document in
all four languages, and page navigation stays in the selected language.

Edit English HTML at the root and translated titles/content in
`translations/ko.py`, `translations/zh.py`, and `translations/ja.py`. Then run:

```sh
python scripts/build_locales.py
python scripts/check_locales.py
```

Commit the generated HTML with the source changes. Hosting needs no build step
or Python runtime. The builder shares navigation, language buttons, contents,
branding, and footers across translations. Policy effective dates and contact
addresses are preserved. Deletion email drafts have localized message bodies
and the existing English subject used by the request process.

## Pages and store fields

| File | Purpose / field |
| --- | --- |
| index.html | Site home; optional product/marketing landing page |
| support.html | Apple Support URL; Google optional website/support resource |
| account-deletion.html | Google account/data-deletion web URL; email-request instructions |
| privacy-choices.html | Optional Apple User Privacy Choices URL |
| privacy-policy.html | Privacy Policy URL for both stores |
| terms-and-conditions.html | Service terms |
| site.css | Shared responsive styling; deploy with the HTML files |

## Proposed URLs

The origin remote is `https://github.com/shashitha-newnop/recollector-policies.git`.
If this repository uses the default project-site GitHub Pages address, the base
would be `https://shashitha-newnop.github.io/recollector-policies/`. A custom domain
or Pages settings may change it. Verify the actual deployment URL before pasting
any address into App Store Connect or Play Console.

Append the filenames above to the verified base URL. Existing
`privacy-policy.html#account-deletion` links continue to work. Relative links
support a project subdirectory and do not assume deployment at domain root.

## Publishing

The existing `.github/workflows/pages.yml` deploys on pushes to main or manual
workflow dispatch. These local edits do not publish the site. Enable GitHub Pages
with GitHub Actions in the repository settings if not already configured. After
publication test every page, mail link and contact on desktop and mobile, without
sign-in. The deletion button opens an email draft; the user must review and send
it. There is no automated deletion form or false success/confirmation screen.

## Operator checks

- Confirm the inherited contacts are monitored and authorized:
  support `jdissanayake@newnop.net`, phone `+82 10-4685-7118`,
  privacy/deletion `nilupalakshantha50@gmail.com`.
- Operate the advertised request process: ownership verification, account/profile
  image and associated-data cleanup, provider cleanup, and retention responses.
- Account and associated personal-data deletion is completed within 21 days of
  receiving a request. Device data is stored temporarily for functionality and
  synchronization and deleted when no longer needed. No numeric device-data or
  backup retention duration has been supplied.
- Policy effective dates and help-page update dates are 31 December 2026.
- Recollector's in-app deletion navigation was commented out in the inspected
  mobile app. A public request page does not enable that control or replace an
  in-app account-deletion requirement. Verify the actual submitted app separately.
- Confirm operator/postal details and backend/provider/hosting statements already
  present in the policy. This page update does not verify those external facts.
- Align the mobile app's configured support contact with the public support page.

No app code, workflow, domain, repository settings or remote deployment was
changed by this content update. No HTML-rendering utility is required or included.

References:
- https://developer.apple.com/help/app-store-connect/reference/app-information/platform-version-information/
- https://developer.apple.com/help/app-store-connect/manage-app-information/manage-app-privacy/
- https://support.google.com/googleplay/android-developer/answer/13327111
