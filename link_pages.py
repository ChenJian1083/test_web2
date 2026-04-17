import os
import re

public_dir = "site/public"
files = [
    "index.html",
    "stores.html",
    "store-detail.html",
    "products.html",
    "product-detail.html"
]

def replace_in_file(filename, replacements):
    path = os.path.join(public_dir, filename)
    if not os.path.exists(path):
        return
    with open(path, "r", encoding="utf-8") as f:
        content = f.read()
    
    for old, new in replacements:
        # Use regex to do more flexible replacements if needed
        # Or simple string replace
        content = content.replace(old, new)
        
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)

# We want to link the header to point back to index.html
# We want to link category buttons to stores.html or products.html
# We want to link "Buy Now" buttons to product-detail.html
# We want to link Store cards to store-detail.html

# It's easier to just use JS to handle clicks on the whole page for demonstration purposes,
# or we can do some smart regex.

def add_global_js(filename):
    path = os.path.join(public_dir, filename)
    if not os.path.exists(path):
        return
    with open(path, "r", encoding="utf-8") as f:
        content = f.read()
    
    js_code = """
<script>
document.addEventListener("DOMContentLoaded", function() {
    // Top Nav / Logo points to index.html
    const headers = document.querySelectorAll('header span, header h1, header div.text-orange-600.font-bold');
    headers.forEach(h => {
        if(h.innerText && h.innerText.includes('UrbanCurator')) {
            h.style.cursor = 'pointer';
            h.addEventListener('click', () => window.location.href = 'index.html');
        }
    });

    // Replace all links globally based on text
    const links = document.querySelectorAll('a');
    links.forEach(a => {
        const t = a.innerText.toLowerCase();
        if (t.includes('dining') || t.includes('beauty') || t.includes('stores')) {
            a.href = 'stores.html';
        } else if (t.includes('buy') || t.includes('deal')) {
            a.href = 'product-detail.html';
        } else if (t.includes('home')) {
            a.href = 'index.html';
        }
    });

    // Make buttons work
    const buttons = document.querySelectorAll('button');
    buttons.forEach(b => {
        const text = b.innerText.toLowerCase();
        if (text.includes('buy now') || text.includes('get deal')) {
            b.addEventListener('click', (e) => {
                e.stopPropagation();
                window.location.href = 'product-detail.html';
            });
        }
    });

    // Make cards clickable
    // In stores.html and index.html, the cards are often divs. We can just add click listeners to images.
    const images = document.querySelectorAll('img');
    images.forEach(img => {
        img.style.cursor = 'pointer';
        img.addEventListener('click', (e) => {
            // Find appropriate target
            if (window.location.pathname.includes('stores.html')) {
                window.location.href = 'store-detail.html';
            } else if (window.location.pathname.includes('products.html')) {
                window.location.href = 'product-detail.html';
            } else {
                // Determine based on some context, default to products or stores
                // Let's just go to store-detail for demo
                window.location.href = 'store-detail.html';
            }
        });
    });

    // Add a sticky floating nav at the bottom right for easy testing
    const testNav = document.createElement('div');
    testNav.style.position = 'fixed';
    testNav.style.bottom = '20px';
    testNav.style.right = '20px';
    testNav.style.backgroundColor = 'rgba(0,0,0,0.8)';
    testNav.style.color = 'white';
    testNav.style.padding = '10px';
    testNav.style.borderRadius = '8px';
    testNav.style.zIndex = '9999';
    testNav.style.display = 'flex';
    testNav.style.flexDirection = 'column';
    testNav.style.gap = '5px';
    testNav.style.fontSize = '12px';
    testNav.innerHTML = `
        <b>Quick Navigation</b>
        <a href="index.html" style="color:#FF6B00">Homepage</a>
        <a href="stores.html" style="color:#FF6B00">Store List</a>
        <a href="store-detail.html" style="color:#FF6B00">Store Detail</a>
        <a href="products.html" style="color:#FF6B00">Product List</a>
        <a href="product-detail.html" style="color:#FF6B00">Product Detail</a>
    `;
    document.body.appendChild(testNav);
});
</script>
"""
    if "Quick Navigation" not in content:
        content = content.replace("</body>", js_code + "</body>")
        with open(path, "w", encoding="utf-8") as f:
            f.write(content)

for f in files:
    add_global_js(f)

print("Linked pages successfully with JS overrides.")
