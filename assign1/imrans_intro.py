from manim import *
import random

class ImransLabIntro(Scene):
    def construct(self):


              # Background color (dark blue)
        self.camera.background_color = "#0d1b2a"

        # Create stars
        stars = VGroup()
        for _ in range(200):  
            x = random.uniform(-7, 7)
            y = random.uniform(-4, 4)
            dot = Dot(point=[x, y, 0], radius=0.015, color=WHITE)
            stars.add(dot)

        self.add(stars)

        # --- Define how stars move ---
        def update_star(star, dt):
            # move star slowly downward
            star.shift(DOWN * dt * 0.5)  

            # recycle star when it goes off-screen
            if star.get_y() < -4:
                star.move_to([random.uniform(-7, 7), 4, 0])

        # Attach updater to every star
        for star in stars:
            star.add_updater(update_star)
   



        # Main title
        # First part of the title (white)
        title_part1 = Text("Welcome to Imran's ", font_size=60, color=WHITE)
        # Second part of the title (pink)
        title_part2 = Text(" Lab", font_size=60, color=PINK).next_to(title_part1, RIGHT, buff=0.2)

        # Group them together
        title = VGroup(title_part1, title_part2)

        # Subtitle
        subtitle = Text(
            "Innovating Education & Research",
            font_size=36,
            color=PINK
        ).next_to(title, DOWN, buff=.7)

        
        logo = ImageMobject("../assets/media/logo.png").scale(1.5).next_to(title, UP)
        
        
        # logo.to_edge(UP)
        logo.scale(0.8).to_edge(UP)


   
        self.add(logo)
        self.play(Write(title),run_time=2)
        self.wait(1)
        self.play(FadeIn(subtitle, shift=UP))
        self.wait(8)
        self.play(FadeOut(title), FadeOut(subtitle))
        self.play(FadeOut(logo))
        
        self.wait(1)


        # Title
        intro_title = Text("About Me", font_size=50, color=WHITE).to_edge(UP)
        self.play(Write(intro_title))
        self.wait(1)

        # Main Content (Name, Fun Fact, Excitement)
        name = Text("👋 Hi, I'm Shojib", font_size=42, color=PINK).next_to(intro_title, DOWN, buff=1)
        fact = Text("✨ Fun fact: Built my first app in university 🚀", font_size=36, color=WHITE).next_to(name, DOWN, buff=0.6)
        reason = Text("💡 Excited to learn & contribute in this internship!", font_size=36, color=PINK).next_to(fact, DOWN, buff=0.6)

        # Animate each line
        self.play(Write(name), run_time=2)
        self.wait(1)
        self.play(FadeIn(fact, shift=UP), run_time=2)
        self.wait(1)
        self.play(FadeIn(reason, shift=UP), run_time=2)
        self.wait(3)
        self.play(FadeOut(name), FadeOut(fact), FadeOut(reason), FadeOut(intro_title))

        last_text = Text("Thanks for watching!", font_size=50, color=WHITE).to_edge(DOWN).next_to(title, DOWN, buff=1)
        


         # Re-display logo and final text

        self.add(logo)
        self.play(Write(title),run_time=2)
        self.play(Write(last_text), run_time=2)
        self.wait(1)
        self.play(FadeOut(last_text), FadeOut(title))
        self.play(FadeOut(logo))
        self.wait(2)
