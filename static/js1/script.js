//// script.js
//$(document).ready(function() {
//    $('#quantity').on('input', function() {
//    $('#intu').on('input', function() {
//        var quantity = $(this).val();
//        var intu = $(this).val();
//        $.ajax({
//            url: '/update_total/',
//            type: 'POST',
//            data: {
//                csrfmiddlewaretoken: $('input[name="csrfmiddlewaretoken"]').val(),  // Include CSRF token
//                quantity: quantity
//                intu:intu
//            },
//            dataType: 'json',
//            success: function(response) {
//                $('#total').text(response.total_amount);
//            },
//            error: function(xhr, status, error) {
//                console.error(status, error);
//            }
//        });
//    });
//});
//$(document).ready(function() {
//    $('#quantity').on('input', function() {
//        var quantity = $(this).val();
//        sendAjaxRequest(quantity);
//    });
//
//    $('#intu').on('input', function() {
//        var intu = $(this).val();
//        sendAjaxRequest(intu);
//    });
//
//    function sendAjaxRequest(value) {
//        $.ajax({
//            url: '/update_total/',
//            type: 'POST',
//            data: {
//                csrfmiddlewaretoken: $('input[name="csrfmiddlewaretoken"]').val(),
//                value: value
//            },
//            dataType: 'json',
//            success: function(response) {
//                $('#total').text(response.total_amount);
//            },
//            error: function(xhr, status, error) {
//                console.error(status, error);
//            }
//        });
//    }
//});
//$(document).ready(function() {
//    $('#quantity').on('input', function() {
//        $('#intu').on('input', function() {
//            var quantity = $(this).val();
//            var intu = $(this).val();
//            $.ajax({
//                url: '/update_total/',
//                type: 'POST',
//                data: {
//                    csrfmiddlewaretoken: $('input[name="csrfmiddlewaretoken"]').val(),
//                    quantity: quantity,
//                    intu: intu
//                },
//                dataType: 'json',
//                success: function(response) {
//                    $('#total').text(response.total_amount);
//                },
//                error: function(xhr, status, error) {
//                    console.error(status, error);
//                }
//            });
//        });
//    });
//});
//$(document).ready(function() {
//    $('#quantity').on('input', function() {
//        var quantity = $(this).val();
//        var intu = $('#intu').val();  // Retrieve the value of #intu separately
//        sendAjaxRequest(quantity, intu);  // Send AJAX request with both values
//    });
//
//    $('#intu').on('input', function() {
//        var intu = $(this).val();
//        var quantity = $('#quantity').val();  // Retrieve the value of #quantity separately
//        sendAjaxRequest(quantity, intu);  // Send AJAX request with both values
//    });
//
//    function sendAjaxRequest(quantity, intu) {
//        $.ajax({
//            url: '/update_total/',
//            type: 'POST',
//            data: {
//                csrfmiddlewaretoken: $('input[name="csrfmiddlewaretoken"]').val(),
//                quantity: quantity,
//                intu: intu
//            },
//            dataType: 'json',
//            success: function(response) {
//                $('#total').text(response.total_amount);
//            },
//            error: function(xhr, status, error) {
//                console.error(status, error);
//            }
//        });
//    }
//});
//$(document).ready(function() {
//        // Function to send AJAX request with quantity value
//        function sendAjaxRequest() {
//            var quantity = $('#quantity').val();
//            $.ajax({
//                url: '/update_total/', // URL to your Django view
//                type: 'POST',
//                data: {
//                    csrfmiddlewaretoken: $('input[name="csrfmiddlewaretoken"]').val(),
//                    quantity: quantity
//                },
//                dataType: 'json',
//                success: function(response) {
//                    $('#total').text('Total Amount: ' + response.total_amount);
//                },
//                error: function(xhr, status, error) {
//                    console.error(status, error);
//                }
//            });
//        }
//
//        // Event handler for decrement button
//        $('.btn-num-product-down').on('click', function() {
//            var quantity = parseInt($('#quantity').val());
//            if (quantity > 1) {
//                $('#quantity').val(quantity - 1);
//                sendAjaxRequest();
//            }
//        });
//
//        // Event handler for increment button
//        $('.btn-num-product-up').on('click', function() {
//            var quantity = parseInt($('#quantity').val());
//            $('#quantity').val(quantity + 1);
//            sendAjaxRequest();
//        });

        // Event handler for input change on quantity
        $('#quantity').on('input', function() {
            sendAjaxRequest();
        });
    });
//$(document).ready(function() {
//        // Function to update total
//        function updateTotal(quantity) {
//            var intu = $('#intu').val(); // Get the value of intu
//            var total = quantity * intu; // Calculate the total
//            $('#total').text('Total: ' + total); // Update the total on the page
//        }
//
//        // Initial call to update total based on the default quantity value
//        updateTotal($('#quantity').val());
//
//        // Event handler for quantity decrease button
//        $('.btn-num-product-down').on('click', function() {
//            var quantity = parseInt($('#quantity').val());
//            if (quantity > 1) {
//                $('#quantity').val(quantity - 1);
//                updateTotal(quantity - 1);
//            }
//        });
//
//        // Event handler for quantity increase button
//        $('.btn-num-product-up').on('click', function() {
//            var quantity = parseInt($('#quantity').val());
//            $('#quantity').val(quantity + 1);
//            updateTotal(quantity + 1);
//        });
//
//        // Event handler for quantity change
//        $('#quantity').on('input', function() {
//            var quantity = parseInt($(this).val());
//            if (!isNaN(quantity) && quantity >= 1) {
//                updateTotal(quantity);
//            } else {
//                // Reset the quantity input if an invalid value is entered
//                $(this).val(1);
//                updateTotal(1);
//            }
//        });

//$(document).ready(function() {
//        // Function to update total
//        function updateTotal() {
//            var quantity = parseInt($('#quantity').val()); // Get the quantity value
//            var intu = parseInt($('#intu').val()); // Get the constant value
//            var total = quantity * intu; // Calculate the total
//            $('#total').text('Total: ' + total); // Update the total on the page
//        }
//
//        // Initial call to update total based on the default values
//        updateTotal();
//
//        // Event handler for quantity decrease button
//        $('.btn-num-product-down').on('click', function() {
//            var quantity = parseInt($('#quantity').val());
//            if (quantity > 1) {
//                $('#quantity').val(quantity - 1);
//                updateTotal();
//            }
//        });
//
//        // Event handler for quantity increase button
//        $('.btn-num-product-up').on('click', function() {
//            var quantity = parseInt($('#quantity').val());
//            $('#quantity').val(quantity + 1);
//            updateTotal();
//        });
//
//        // Event handler for input change on intu
//        $('#intu').on('input', function() {
//            updateTotal();
//        });
//    });
//$(document).ready(function() {
//        // Function to update total
//        function updateTotal() {
//            var quantity = parseInt($('#quantity').val()); // Get the quantity value
//            var intu = parseInt($('#intu').val()); // Get the constant value
//            var total = quantity * intu; // Calculate the total
//            $('#total').text('Total: ' + total); // Update the total on the page
//        }
//
//        // Initial call to update total based on the default values
//        updateTotal();
//
//        // Event handler for quantity decrease button
//        $('.btn-num-product-down').on('click', function() {
//            var quantity = parseInt($('#quantity').val());
//            if (quantity > 1) {
//                $('#quantity').val(quantity - 1);
//                updateTotal();
//            }
//        });
//
//        // Event handler for quantity increase button
//        $('.btn-num-product-up').on('click', function() {
//            var quantity = parseInt($('#quantity').val());
//            $('#quantity').val(quantity + 1);
//            updateTotal();
//        });
//
//        // Event handler for input change on intu
//        $('#intu').on('input', function() {
//            updateTotal();
//        });
//
//        // Event handler for input change on quantity
//        $('#quantity').on('input', function() {
//            updateTotal();
//        });
//    });
// $(document).ready(function() {
//        // Event handler for clicking the calculate total button
//        $('#calculate-total').on('click', function() {
//            var quantity = $('#quantity').val();
//            var intu = $('#intu').val();
//            // Make an AJAX request to the Django view
//            $.ajax({
//                url: '/update_total/', // URL of the Django view that handles the calculation
//                type: 'POST',
//                data: {
//                    quantity: quantity,
//                    intu: intu,
//                    csrfmiddlewaretoken: '{{ csrf_token }}' // Include CSRF token
//                },
//                success: function(response) {
//                    // Update the total on the page with the received value
//                    $('#total').text('Total: ' + response.total);
//                },
//                error: function(xhr, status, error) {
//                    console.error(status, error);
//                }
//            });
//        });
//    });
$(document).ready(function() {
        // Function to update total
        function updateTotal() {
            var quantity = parseInt($('#quantity').val()); // Get the quantity value
            var intu = parseFloat($('#intu').val()); // Get the constant value
            var total = quantity * intu; // Calculate the total
            $('#total').text('Total: ' + total); // Update the total on the page
        }

        // Initial call to update total based on the default values
        updateTotal();

        // Event handler for quantity decrease button
        $('.btn-num-product-down').on('click', function() {
            var quantity = parseInt($('#quantity').val());
            if (quantity > 1) {
                $('#quantity').val(quantity - 1);
                updateTotal();
            }
        });

        // Event handler for quantity increase button
        $('.btn-num-product-up').on('click', function() {
            var quantity = parseInt($('#quantity').val());
            $('#quantity').val(quantity + 1);
            updateTotal();
        });

        // Event handler for input change on intu
        $('#intu').on('input', function() {
            updateTotal();
        });
    });