import gradio as gr

def interpolation_search(arr_str, target):
    arr = list(map(int, arr_str.split()))
    x = int(target)

    low = 0
    high = len(arr) - 1

    while low <= high and arr[low] <= x <= arr[high]:
        if arr[high] == arr[low]:
            if arr[low] == x:
                return f"Found at index {low}"
            break

        pos = low + ((x - arr[low]) * (high - low)) // (arr[high] - arr[low])

        if arr[pos] == x:
            return f"Found at index {pos}"
        elif arr[pos] < x:
            low = pos + 1
        else:
            high = pos - 1

    return "Not Found"

demo = gr.Interface(
    fn=interpolation_search,
    inputs=[
        gr.Textbox(label="Sorted Array (space separated)"),
        gr.Number(label="Target")
    ],
    outputs="text",
    title="Interpolation Search Visualizer"
)

demo.launch()