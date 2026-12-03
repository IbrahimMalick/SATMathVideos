"""Figures for the AWS certification lessons: a weighted bar and a VPC.

Two pictures, plus one small helper for a row of headline numbers.

  * ``DomainSplit``  one bar cut in proportion to what each exam domain
                     is worth. The widths come from the same numbers as
                     the printed percentages, so the picture cannot
                     disagree with them, and two domains worth more than
                     half the paper look like more than half a bar --
                     which is the claim the narration makes and the one
                     a list of percentages cannot show.
  * ``VpcDiagram``   a VPC with a public and a private subnet and what
                     sits in each. The lesson asks why a resource
                     belongs in a private subnet; that question needs a
                     boundary on screen, not a sentence.
  * ``headline``     two or three large numbers with a word under each,
                     for "65 questions, 130 minutes, 720 to pass".

``DomainSplit`` is not ``SectionSplit`` from components.exam_shape, which
also cuts one bar by weight. That one prints each section's name under
its own block, and here the names are long enough ("Design
High-Performing Architectures") that under a 24% block they would have
to be shrunk under the legibility floor. This figure carries a short
label under each block and leaves the full name to the scene's caption,
which suits a narration that introduces the domains one at a time.

Sized for the 14.22 x 8 landscape frame at scale 1.0. Where a label will
not fit these raise rather than shrink.

``measure()`` prints every figure's extents and checks the weights add
up; run it as ``python -m components.aws`` from the repo root.
"""

from manim import Rectangle, RoundedRectangle, VGroup, DOWN, LEFT, UP

from brand import (
    CHARCOAL,
    DISPLAY_SIZE,
    GAP_MD,
    GAP_SM,
    GREY,
    LABEL_SIZE,
    MARGIN_SIZE,
    SAGE,
    SLATE,
    TERRACOTTA,
    mono,
    serif,
)

FRAME_SAFE = 12.6

# The four scored domains of SAA-C03, as the exam guide weights them.
DOMAINS = [
    ("Design Secure Architectures", "Secure", 30),
    ("Design Resilient Architectures", "Resilient", 26),
    ("Design High-Performing Architectures", "Performance", 24),
    ("Design Cost-Optimized Architectures", "Cost", 20),
]


class DomainSplit(VGroup):
    """One bar, cut by weight, with a short label under each block.

    ``parts`` is a list of (full name, short label, weight). The weights
    must add to 100: a bar that silently normalised 95 into a full width
    would draw a complete paper out of an incomplete one.
    """

    def __init__(self, parts, width=11.4, height=1.25, size=DISPLAY_SIZE,
                 label_size=MARGIN_SIZE, color=SLATE, fills=(0.18, 0.08)):
        super().__init__()
        total = sum(weight for _, _, weight in parts)
        if total != 100:
            raise ValueError(
                f"The domain weights add to {total}, not 100. A bar cut "
                "from weights that do not add up draws a whole paper out "
                "of part of one.")

        self.names = [name for name, _, _ in parts]
        self.weights = [weight for _, _, weight in parts]
        self.blocks, self.shares, self.labels = VGroup(), VGroup(), VGroup()

        left = -width / 2
        for index, (name, short, weight) in enumerate(parts):
            span = width * weight / total
            block = Rectangle(width=span, height=height, color=color,
                              stroke_width=2.5)
            block.set_fill(color, opacity=fills[index % len(fills)])
            block.move_to([left + span / 2, 0, 0])

            share = serif(f"{weight}%", size, CHARCOAL)
            share.move_to(block)

            label = serif(short, label_size, GREY)
            if label.width > span - GAP_SM * 0.5:
                raise ValueError(
                    f"Label {short!r} is {label.width:.2f} units wide "
                    f"under a block only {span:.2f} wide. Shorten it "
                    "rather than letting it shrink.")
            label.next_to(block, DOWN, buff=GAP_SM * 0.8)

            self.blocks.add(block)
            self.shares.add(share)
            self.labels.add(label)
            left += span

        self.add(self.blocks, self.shares, self.labels)
        self.bar_width, self.bar_height = width, height

    def light(self, index, color=TERRACOTTA):
        return [self.blocks[index].animate.set_stroke(color)
                .set_fill(color, opacity=0.22),
                self.shares[index].animate.set_color(color)]

    def settle(self, index, color=SLATE, fills=(0.18, 0.08)):
        return [self.blocks[index].animate.set_stroke(color)
                .set_fill(color, opacity=fills[index % len(fills)]),
                self.shares[index].animate.set_color(CHARCOAL)]

    def through(self, count, color=SAGE, stroke=5):
        """A sweep under the first ``count`` blocks, and what it is worth.

        Returns (line, label). The label is computed from the weights, so
        "more than half" is read off the same numbers that set the
        widths rather than asserted beside them.
        """
        if not 1 <= count <= len(self.blocks):
            raise ValueError(
                f"Cannot sweep {count} of {len(self.blocks)} blocks.")
        from manim import Line

        share = sum(self.weights[:count])
        left = self.blocks[0].get_left()[0]
        right = self.blocks[count - 1].get_right()[0]
        y = self.labels.get_bottom()[1] - GAP_SM * 0.9
        line = Line([left, y, 0], [right, y, 0], color=color,
                    stroke_width=stroke)
        label = serif(f"{share}% of the scored content", LABEL_SIZE, color)
        label.next_to(line, DOWN, buff=GAP_SM * 0.8)
        label.move_to([(left + right) / 2, label.get_center()[1], 0])
        return line, label


class VpcDiagram(VGroup):
    """A VPC, a public subnet and a private subnet, and what is in each.

    Every box is addressable, because the lesson's question -- why does
    this resource sit in the private subnet -- is answered by pointing
    at one box while the boundary stays on screen.
    """

    def __init__(self, public=("Load balancer",),
                 private=("App server", "Database"),
                 width=10.4, height=4.3, size=MARGIN_SIZE, color=SLATE,
                 subnet_color=GREY, safe=FRAME_SAFE):
        super().__init__()
        self.shell = RoundedRectangle(width=width, height=height,
                                      corner_radius=0.14, color=color,
                                      stroke_width=3)
        self.shell.set_fill(color, opacity=0.05)
        # Measured in from the corner rather than placed next to it.
        # next_to(corner, DOWN + LEFT) puts the label outside the shell
        # and a shift back inside left the V sitting on the border.
        self.name = mono("VPC", size, color)
        self.name.move_to(self.shell.get_corner(UP + LEFT))
        self.name.shift([self.name.width / 2 + GAP_SM * 1.6,
                         -self.name.height / 2 - GAP_SM * 1.2, 0])

        inner_w = (width - GAP_MD * 3) / 2
        inner_h = height - GAP_MD * 2.6
        # Three groups, each addressable by name. An earlier version put
        # the subnet rectangles and the boxes inside them into one group
        # in alternating order, and a scene that wanted "the two subnet
        # outlines" had to know that meant members 0 and 2.
        self.frames, self.stacks = VGroup(), VGroup()
        self.subnets, self.subnet_names, self.boxes = (
            VGroup(), VGroup(), [[], []])

        for index, (title, members) in enumerate(
                (("Public subnet", public), ("Private subnet", private))):
            centre = (index - 0.5) * (inner_w + GAP_MD)
            subnet = Rectangle(width=inner_w, height=inner_h,
                               color=subnet_color, stroke_width=2)
            subnet.move_to([centre, -GAP_MD * 0.5, 0])
            label = serif(title, size, subnet_color)
            label.next_to(subnet, UP, buff=GAP_SM * 0.6)
            self.frames.add(subnet)
            self.subnets.add(subnet)
            self.subnet_names.add(label)

            stack = VGroup()
            for text in members:
                box = Rectangle(width=inner_w - GAP_MD * 1.2, height=0.9,
                                color=color, stroke_width=2.5)
                box.set_fill(color, opacity=0.12)
                body = serif(text, size, CHARCOAL)
                if body.width > box.width - GAP_SM:
                    raise ValueError(
                        f"{text!r} is {body.width:.2f} units wide in a box "
                        f"{box.width:.2f} wide. Shorten it.")
                stack.add(VGroup(box, body))
                body.move_to(box)
            stack.arrange(DOWN, buff=GAP_SM * 1.1)
            stack.move_to(subnet)
            for member in stack:
                self.boxes[index].append(member)
            self.stacks.add(stack)
            self.subnets.add(stack)

        self.add(self.shell, self.name, self.subnets, self.subnet_names)
        if self.width > safe:
            raise ValueError(
                f"The VPC diagram is {self.width:.2f} units wide, over the "
                f"{safe:.2f} the frame allows.")

    def box(self, side, index=0):
        """One resource: side 0 is the public subnet, 1 the private."""
        return self.boxes[side][index]

    def light(self, side, index=0, color=TERRACOTTA):
        box, label = self.box(side, index)
        return [box.animate.set_stroke(color).set_fill(color, opacity=0.2),
                label.animate.set_color(color)]

    def settle(self, side, index=0, color=SLATE):
        box, label = self.box(side, index)
        return [box.animate.set_stroke(color).set_fill(color, opacity=0.12),
                label.animate.set_color(CHARCOAL)]


def headline(pairs, size=DISPLAY_SIZE, label_size=LABEL_SIZE, gap=GAP_MD * 2.4,
             color=CHARCOAL, label_color=GREY, width=FRAME_SAFE):
    """Big numbers with a word under each. Returns (group, columns).

    Each column is handed back so a scene can bring one in at a time;
    the narration says these numbers one at a time, and a row that
    arrived all at once would be three reveals spent on one beat.
    """
    from manim import RIGHT

    columns = VGroup()
    for number, caption in pairs:
        figure = serif(str(number), size, color)
        label = serif(caption, label_size, label_color)
        label.next_to(figure, DOWN, buff=GAP_SM * 0.9)
        columns.add(VGroup(figure, label))
    columns.arrange(RIGHT, buff=gap, aligned_edge=UP)
    if columns.width > width:
        raise ValueError(
            f"A headline row of {[p[1] for p in pairs]} is "
            f"{columns.width:.2f} units wide, over the {width:.2f} the "
            "frame allows.")
    return columns, list(columns)


def measure():
    """Print the extents, and check what these figures assert."""
    from manim import config

    config.background_color = "#F4F0E6"

    split = DomainSplit(DOMAINS)
    print(f"DomainSplit   {split.width:5.2f} x {split.height:5.2f}")
    line, label = split.through(2)
    print(f"  sweep       {line.width:5.2f}  {label.text!r}")
    print(f"  weights     {split.weights} -> {sum(split.weights)}")

    vpc = VpcDiagram()
    print(f"VpcDiagram    {vpc.width:5.2f} x {vpc.height:5.2f}")

    row, _ = headline([("65", "questions"), ("130", "minutes"),
                       ("720", "to pass")])
    print(f"headline      {row.width:5.2f} x {row.height:5.2f}")


if __name__ == "__main__":
    measure()
