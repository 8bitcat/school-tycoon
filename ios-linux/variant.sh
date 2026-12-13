# Varianten för bygget i WSL (kopierat från mobilfabriken/ios-linux, 2026-12-13). School Tycoon har bara en variant.
#   . ios-linux/variant.sh [schooltycoon]     sätter VARIANT APPNAMN BUNDLE APPID NAMN SCHEMA
# APPNAMN = SwiftPM-produkten (körbara filen, modulen, ~/xt/<APPNAMN>, ~/xt/ut/<APPNAMN>.ipa).
# APPID = appens Apple ID i App Store Connect.
VARIANT=${1:-schooltycoon}
case "$VARIANT" in
  schooltycoon) APPNAMN=SchoolTycoon; BUNDLE=io.eightbitcat.schooltycoon; APPID=6846571825; NAMN="School Tycoon"; SCHEMA=schooltycoon ;;
  *) echo "okänd variant «$VARIANT» (schooltycoon)" >&2; return 1 2>/dev/null || exit 1 ;;
esac
export VARIANT APPNAMN BUNDLE APPID NAMN SCHEMA
