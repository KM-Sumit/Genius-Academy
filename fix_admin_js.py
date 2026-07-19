import re

with open("admin.html", "r", encoding="utf-8") as f:
    content = f.read()

# The block of code we accidentally duplicated is exactly this pattern:
#         // --- Edit Modal Logic ---
#         ... down to
#         editModal.addEventListener('click', (e) => {
#             if(e.target === editModal) closeEditModal();
#         });

pattern = re.compile(r'\s*// --- Edit Modal Logic ---.*?\s*editModal\.addEventListener\(\'click\', \(e\) => \{\s*if\(e\.target === editModal\) closeEditModal\(\);\s*\}\);', re.DOTALL)

# Remove all occurrences
cleaned_content = re.sub(pattern, '', content)

# Now add it back just ONCE at the end of the last script block, right before </script> for the main logic.
# The main script block is at the bottom.
js_code = """
        // --- Edit Modal Logic ---
        const editModal = document.getElementById('editModal');
        const editModalContent = document.getElementById('editModalContent');
        const editModalTitle = document.getElementById('editModalTitle');
        const editModalForm = document.getElementById('editModalForm');

        function openEditModal(type, fields) {
            editModalTitle.innerText = 'Edit ' + type;
            editModalForm.innerHTML = fields.map(field => `
                <div>
                    <label class="block text-sm font-bold text-slate-600 mb-1">${field}</label>
                    ${field.toLowerCase().includes('text') || field.toLowerCase().includes('details') 
                        ? `<textarea class="w-full bg-slate-50 border border-slate-300 rounded-lg px-4 py-2 text-slate-800 focus:outline-none focus:border-brandOrange font-medium" rows="3"></textarea>` 
                        : `<input type="text" class="w-full bg-slate-50 border border-slate-300 rounded-lg px-4 py-2 text-slate-800 focus:outline-none focus:border-brandOrange font-medium">`}
                </div>
            `).join('');

            editModal.classList.remove('hidden');
            editModal.classList.add('flex');
            setTimeout(() => {
                editModal.classList.remove('opacity-0');
                editModalContent.classList.remove('scale-95');
                editModalContent.classList.add('scale-100');
            }, 10);
        }

        function closeEditModal() {
            editModal.classList.add('opacity-0');
            editModalContent.classList.remove('scale-100');
            editModalContent.classList.add('scale-95');
            setTimeout(() => {
                editModal.classList.add('hidden');
                editModal.classList.remove('flex');
            }, 300);
        }

        function saveEditModal() {
            showAdminToast("Changes saved successfully!");
            closeEditModal();
        }

        editModal.addEventListener('click', (e) => {
            if(e.target === editModal) closeEditModal();
        });
"""

# Let's insert it before the LAST </script> tag in the file
last_script_idx = cleaned_content.rfind("</script>")
if last_script_idx != -1:
    cleaned_content = cleaned_content[:last_script_idx] + js_code + "\n    " + cleaned_content[last_script_idx:]

with open("admin.html", "w", encoding="utf-8") as f:
    f.write(cleaned_content)
