function showCart() {
    fetch("/api/cart")
        .then(res => res.json())
        .then(data => console.log("Cart:", data));
}
