
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Normal Loading</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            max-width: 800px;
            margin: 20px auto;
            padding: 0 20px;
        }
        #output {
            margin-top: 20px;
            padding: 15px;
            border: 1px solid #ccc;
            border-radius: 5px;
            min-height: 100px;
        }
        #status {
            color: #666;
            font-style: italic;
        }
    </style>
</head>
<body>
    <h1>Normal Loading</h1>
    <button onclick="loadContent()">Load Content</button>

    <div id="status"></div>
    <div id="output"></div>

    <script>
        function loadContent() {
            const status = document.getElementById('status');
            const output = document.getElementById('output');
            
            status.textContent = 'Loading...';
            output.textContent = '';
            
            fetch('normal.php')
                .then(response => response.text())
                .then(text => {
                    output.textContent = text;
                    status.textContent = 'Loading complete!';
                });
        }
    </script>
</body>
</html> 