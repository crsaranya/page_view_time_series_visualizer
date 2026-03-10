from time_series_visualizer import draw_line_plot, draw_bar_plot, draw_box_plot


def main():
    print("Generating Line Plot...")
    draw_line_plot()

    print("Generating Bar Plot...")
    draw_bar_plot()

    print("Generating Box Plot...")
    draw_box_plot()

    print("All plots generated successfully!")


if __name__ == "__main__":
    main()