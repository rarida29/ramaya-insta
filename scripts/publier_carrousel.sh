#!/usr/bin/env bash
# Publie un carrousel Instagram sur @ramaya_voyages à partir d'un dossier du dépôt.
# Usage : scripts/publier_carrousel.sh <dossier> [--test]
# Le dossier suit la règle de nommage (voir README) : <dossier>_01.jpg, _02.jpg… et <dossier>_legende.txt. Les images doivent être poussées
# sur la branche indiquée par BRANCHE (servies par raw.githubusercontent.com).
# --test : crée seulement les conteneurs des images, sans rien publier.
set -euo pipefail
IG=17841423636517842
API=https://graph.facebook.com/v21.0
BRANCHE=${BRANCHE:-claude/keen-lamport-6kgwvl}
DOSSIER=${1:?dossier manquant}; DOSSIER=${DOSSIER%/}; MODE=${2:-}; NOM=$(basename "$DOSSIER")
BASE="https://raw.githubusercontent.com/rarida29/ramaya-insta/$BRANCHE/$DOSSIER"
ids=()
for f in $(cd "$DOSSIER" && ls "${NOM}"_[0-9][0-9].jpg | sort); do
  r=$(curl -s -X POST "$API/$IG/media" --form-string "image_url=$BASE/$f" --form-string "is_carousel_item=true")
  id=$(echo "$r" | python3 -c 'import sys,json;print(json.load(sys.stdin).get("id",""))')
  [ -n "$id" ] || { echo "Échec image $f : $r"; exit 1; }
  echo "image $f -> $id"; ids+=("$id")
done
[ "$MODE" = "--test" ] && { echo "TEST OK : ${#ids[@]} images acceptées, rien publié."; exit 0; }
children=$(IFS=,; echo "${ids[*]}")
r=$(curl -s -X POST "$API/$IG/media" --form-string "media_type=CAROUSEL" --form-string "children=$children" --form-string "caption=$(cat "$DOSSIER/${NOM}_legende.txt")")
cid=$(echo "$r" | python3 -c 'import sys,json;print(json.load(sys.stdin).get("id",""))')
[ -n "$cid" ] || { echo "Échec carrousel : $r"; exit 1; }
for i in $(seq 1 20); do
  st=$(curl -s "$API/$cid?fields=status_code" | python3 -c 'import sys,json;print(json.load(sys.stdin).get("status_code",""))')
  [ "$st" = "FINISHED" ] && break; [ "$st" = "ERROR" ] && { echo "Erreur de traitement"; exit 1; }; sleep 5
done
r=$(curl -s -X POST "$API/$IG/media_publish" --form-string "creation_id=$cid")
mid=$(echo "$r" | python3 -c 'import sys,json;print(json.load(sys.stdin).get("id",""))')
[ -n "$mid" ] || { echo "Échec publication : $r"; exit 1; }
curl -s "$API/$mid?fields=permalink,timestamp"; echo
