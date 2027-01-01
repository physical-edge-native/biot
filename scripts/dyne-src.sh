# Sourced by ci-check.sh and tutorial_room.sh, from the repository root: sets DYNE_SRC to a Dyne checkout, whose 2D heat
# solver biot uses. A DYNE_SRC that is already set is kept; else the commit in DYNE_REV is fetched into target/dyne-src,
# and fetched again when DYNE_REV has moved (an older checkout would give the old heat solver).
if [ -z "${DYNE_SRC:-}" ]; then
  DYNE_SRC="target/dyne-src"
  rev="$(tr -d '\r\n' < DYNE_REV)"
  if [ "$(git -C "$DYNE_SRC" rev-parse HEAD 2> /dev/null || true)" != "$rev" ]; then
    git init -q "$DYNE_SRC"
    git -C "$DYNE_SRC" fetch -q --depth 1 https://github.com/physical-edge-native/dyne "$rev"
    git -C "$DYNE_SRC" checkout -q FETCH_HEAD
  fi
fi
export DYNE_SRC
