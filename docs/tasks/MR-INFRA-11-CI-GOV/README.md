# MR-INFRA-11-CI-GOV — Go Security Toolchain Auto-Resolution (GOTOOLCHAIN=auto)

## English Summary
- **Repository:** `WORLD-OF-METARANG/ci-actions`
- **Deliverables:** Configured `GOTOOLCHAIN=auto` in `actions/stack-go/action.yml` so `govulncheck@latest` (requiring Go >= 1.26) and `gosec@latest` install and execute cleanly across all Go repositories regardless of their minimum `go.mod` version.

## خلاصه فارسی
ارتقای اکشن امنیتی `actions/stack-go` با فعال‌سازی `GOTOOLCHAIN=auto` جهت رفع خطای عدم تطابق نسخه کامپایلر در نصب `govulncheck` و `gosec` انجام و تست شد.
