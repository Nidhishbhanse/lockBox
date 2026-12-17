def build_chart(parent):
    from matplotlib.figure import Figure
    from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

    lengths = list(range(4, 9))
    combinations = [10 ** n for n in lengths]

    fig = Figure(
        figsize=(8, 5),
        dpi=100,
        facecolor="#24283B"
    )

    ax = fig.add_subplot(111)

    ax.set_facecolor("#24283B")

    ax.bar(
        lengths,
        [count - 1 for count in combinations],
        bottom=1,
        color="#7AA2F7",
        width=0.55
    )

    ax.set_yscale("log")

    ax.set_title(
        "NUMERIC PIN SEARCH SPACE",
        color="#C0CAF5",
        fontsize=14,
        pad=20
    )

    ax.set_xlabel(
        "PIN length",
        color="#C0CAF5"
    )

    ax.set_ylabel(
        "Combinations (log scale)",
        color="#C0CAF5"
    )

    ax.set_xticks(lengths)

    ax.tick_params(colors="#C0CAF5")

    ax.grid(
        axis="y",
        color="#414868",
        linestyle="--",
        alpha=0.5
    )

    ax.set_axisbelow(True)

    for spine in ax.spines.values():
        spine.set_color("#414868")

    fig.tight_layout()

    canvas = FigureCanvasTkAgg(fig, master=parent)

    canvas.draw()

    canvas.get_tk_widget().pack(
        fill="both",
        expand=True,
        padx=20,
        pady=20
    )

    return canvas
