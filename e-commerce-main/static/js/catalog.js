function cartItemKey(p) {
  return [
    String(p.name || "").trim(),
    String(p.brand || "").trim(),
    String(p.price),
    String(p.image_url || "").trim(),
  ].join("\u0001");
}

document.querySelectorAll(".add-to-cart").forEach(function (btn) {
  btn.addEventListener("click", function () {
    var raw = btn.getAttribute("data-product");
    if (!raw) {
      console.error("add-to-cart: missing data-product");
      return;
    }
    try {
      var product = JSON.parse(raw);
      var cart = JSON.parse(localStorage.getItem("cart") || "[]");
      var key = cartItemKey(product);
      var already = cart.some(function (item) {
        return cartItemKey(item) === key;
      });
      if (already) {
        showToast("Item already added in cart", { variant: "info" });
        return;
      }
      cart.push(product);
      localStorage.setItem("cart", JSON.stringify(cart));
      showToast("Item added to cart", { variant: "success" });
    } catch (e) {
      console.error("add-to-cart: invalid JSON", e);
      showToast("Could not add item. Please refresh the page.", { variant: "error" });
    }
  });
});
