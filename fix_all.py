# Fix admin.html - rewrite the entire JS section properly
adm = open("admin.html","r").read()

# Remove the two broken head scripts that contain leftover code
import re
# Clean up the corrupted head scripts  
adm = re.sub(r'(<script src="https://cdn\.tailwindcss\.com">)\s*(.*?)\s*(</script>)', r'\1\3', adm, flags=re.DOTALL)
adm = re.sub(r'(<script src="https://code\.iconify\.design[^>]+">)\s*(.*?)\s*(</script>)', r'\1\3', adm, flags=re.DOTALL)

open("admin.html","w").write(adm)
print("Head scripts cleaned")

# Now check what remains
import re
scripts = re.findall(r'<script>([\s\S]*?)</script>', adm)
print(f"Inline scripts: {len(scripts)}")
for i,s in enumerate(scripts):
    print(f"Script {i+1} len={len(s.strip())} brace_diff={s.count('{')-s.count('}')}")
