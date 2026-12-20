---
description: C coding standards, memory safety, and undefined-behavior guardrails
activation: glob
globs:
  - "**/*.c"
  - "**/*.h"
---

# C Rules

- Follow existing repository formatter, linter, and build settings (`.clang-format`, `.clang-tidy`, compiler standard such as C11/C17/C23); keep internal functions/variables `static` and protect headers with include guards or `#pragma once` per project convention.
- Avoid undefined behavior: initialize variables before use, verify pointer nullability and array bounds, avoid signed integer overflow, strict-aliasing violations, and use-after-free or double-free.
- Check every fallible return value (`malloc`/`calloc`/`realloc`, I/O, syscalls, `snprintf`, and `strtol`/`strtoul` instead of `atoi`); on `realloc` failure, keep the original pointer intact to prevent leaks.
- Make memory and resource ownership explicit and use consistent single-exit cleanup (`goto cleanup`) so all error paths release allocations, file descriptors, and locks.
- Never use unbounded string or input functions (`gets`, `strcpy`, `strcat`, `sprintf`, `vsprintf`, unbounded `scanf("%s")`); pass explicit buffer sizes (`snprintf`, `strnlen`, bounds-checked `memcpy`) and handle truncation explicitly.
- Guard allocation size calculations (`count * size`) against integer overflow, and make `size_t`/signed conversions explicit to avoid silent narrowing or sign-flip bugs.
- Use fixed-width integer types (`<stdint.h>`, `<stdbool.h>`, `size_t`) for binary/wire formats and public APIs, mark read-only parameters `const`, and never pass untrusted input as a `printf`/`syslog` format string.
- Prefer check-only local validation using the project's existing toolchain (`clang-format --dry-run --Werror`, `clang-tidy`, compiler warnings `-Wall -Wextra`, tests, and ASan/UBSan when configured) within authorized scopes without triggering unapproved network fetches.
