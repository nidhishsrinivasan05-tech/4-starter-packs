#!/usr/bin/env python3
"""
Comprehensive Study Material: Heat Transfer & Thermodynamics
Generates a detailed PDF covering all 5 units with formulas, diagrams, examples, and questions.
"""

from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm, mm, inch
from reportlab.lib.colors import HexColor, black, white, blue, red, green, grey
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_JUSTIFY
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
    PageBreak, ListFlowable, ListItem, KeepTogether, Image
)
from reportlab.lib import colors
from reportlab.graphics.shapes import Drawing, Line, Rect, Circle, String, Polygon
from reportlab.graphics import renderPDF
from reportlab.graphics.charts.lineplots import LinePlot
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch
import numpy as np
import os
import io

# Page setup
PAGE_WIDTH, PAGE_HEIGHT = A4
MARGIN = 2 * cm

# Create output directory for diagrams
os.makedirs('/projects/sandbox/diagrams', exist_ok=True)


# ==================== STYLES ====================
def get_styles():
    styles = getSampleStyleSheet()
    
    styles.add(ParagraphStyle(
        name='UnitTitle',
        parent=styles['Heading1'],
        fontSize=22,
        textColor=HexColor('#1a237e'),
        spaceAfter=20,
        spaceBefore=30,
        alignment=TA_CENTER,
        fontName='Helvetica-Bold'
    ))
    
    styles.add(ParagraphStyle(
        name='TopicTitle',
        parent=styles['Heading2'],
        fontSize=16,
        textColor=HexColor('#283593'),
        spaceAfter=12,
        spaceBefore=20,
        fontName='Helvetica-Bold'
    ))
    
    styles.add(ParagraphStyle(
        name='SubTopic',
        parent=styles['Heading3'],
        fontSize=13,
        textColor=HexColor('#3949ab'),
        spaceAfter=8,
        spaceBefore=14,
        fontName='Helvetica-Bold'
    ))
    
    styles.add(ParagraphStyle(
        name='BodyText2',
        parent=styles['Normal'],
        fontSize=11,
        leading=16,
        spaceAfter=8,
        alignment=TA_JUSTIFY,
        fontName='Helvetica'
    ))
    
    styles.add(ParagraphStyle(
        name='Formula',
        parent=styles['Normal'],
        fontSize=12,
        leading=18,
        spaceAfter=10,
        spaceBefore=10,
        alignment=TA_CENTER,
        fontName='Courier-Bold',
        textColor=HexColor('#b71c1c'),
        backColor=HexColor('#fff3e0'),
        borderWidth=1,
        borderColor=HexColor('#ff8f00'),
        borderPadding=8
    ))
    
    styles.add(ParagraphStyle(
        name='Example',
        parent=styles['Normal'],
        fontSize=11,
        leading=15,
        spaceAfter=6,
        spaceBefore=6,
        leftIndent=20,
        fontName='Helvetica',
        textColor=HexColor('#1b5e20')
    ))
    
    styles.add(ParagraphStyle(
        name='ExampleTitle',
        parent=styles['Normal'],
        fontSize=12,
        leading=16,
        spaceAfter=6,
        spaceBefore=12,
        fontName='Helvetica-Bold',
        textColor=HexColor('#e65100')
    ))
    
    styles.add(ParagraphStyle(
        name='QuestionTitle',
        parent=styles['Normal'],
        fontSize=14,
        leading=18,
        spaceAfter=10,
        spaceBefore=16,
        fontName='Helvetica-Bold',
        textColor=HexColor('#4a148c')
    ))
    
    styles.add(ParagraphStyle(
        name='Question',
        parent=styles['Normal'],
        fontSize=11,
        leading=15,
        spaceAfter=4,
        leftIndent=15,
        fontName='Helvetica'
    ))
    
    styles.add(ParagraphStyle(
        name='Note',
        parent=styles['Normal'],
        fontSize=10,
        leading=14,
        spaceAfter=8,
        spaceBefore=8,
        leftIndent=20,
        fontName='Helvetica-Oblique',
        textColor=HexColor('#0d47a1'),
        backColor=HexColor('#e3f2fd'),
        borderWidth=1,
        borderColor=HexColor('#1565c0'),
        borderPadding=6
    ))
    
    return styles


# ==================== DIAGRAM GENERATION ====================
def create_closed_system_diagram():
    fig, ax = plt.subplots(1, 1, figsize=(6, 4))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 7)
    ax.set_aspect('equal')
    ax.axis('off')
    
    # System boundary
    rect = mpatches.FancyBboxPatch((2, 1.5), 6, 4, boxstyle="round,pad=0.3",
                                     facecolor='#e3f2fd', edgecolor='#1565c0', linewidth=2)
    ax.add_patch(rect)
    ax.text(5, 3.5, 'SYSTEM\n(Fixed mass)\nNo mass transfer', ha='center', va='center',
            fontsize=12, fontweight='bold', color='#1a237e')
    ax.text(5, 6.2, 'System Boundary', ha='center', va='center', fontsize=10, color='#1565c0')
    
    # Heat arrow
    ax.annotate('Q (Heat)', xy=(2, 3.5), xytext=(0, 3.5),
                arrowprops=dict(arrowstyle='->', color='red', lw=2),
                fontsize=11, color='red', fontweight='bold')
    
    # Work arrow
    ax.annotate('W (Work)', xy=(9.5, 3.5), xytext=(8, 3.5),
                arrowprops=dict(arrowstyle='->', color='green', lw=2),
                fontsize=11, color='green', fontweight='bold')
    
    ax.set_title('Closed System (No mass crosses boundary)', fontsize=12, fontweight='bold')
    plt.tight_layout()
    plt.savefig('/projects/sandbox/diagrams/closed_system.png', dpi=150, bbox_inches='tight')
    plt.close()

def create_open_system_diagram():
    fig, ax = plt.subplots(1, 1, figsize=(7, 4.5))
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 7)
    ax.set_aspect('equal')
    ax.axis('off')
    
    # System boundary (control volume)
    rect = mpatches.FancyBboxPatch((3, 1), 6, 5, boxstyle="round,pad=0.2",
                                     facecolor='#e8f5e9', edgecolor='#2e7d32', linewidth=2, linestyle='--')
    ax.add_patch(rect)
    ax.text(6, 3.5, 'CONTROL\nVOLUME', ha='center', va='center',
            fontsize=13, fontweight='bold', color='#1b5e20')
    
    # Mass in
    ax.annotate('', xy=(3, 3.5), xytext=(0.5, 3.5),
                arrowprops=dict(arrowstyle='->', color='blue', lw=2.5))
    ax.text(1.5, 4.2, 'Mass in\n(m_in)', ha='center', fontsize=10, color='blue', fontweight='bold')
    
    # Mass out
    ax.annotate('', xy=(11.5, 3.5), xytext=(9, 3.5),
                arrowprops=dict(arrowstyle='->', color='blue', lw=2.5))
    ax.text(10.5, 4.2, 'Mass out\n(m_out)', ha='center', fontsize=10, color='blue', fontweight='bold')
    
    # Heat
    ax.annotate('Q', xy=(6, 6), xytext=(6, 6.8),
                arrowprops=dict(arrowstyle='->', color='red', lw=2),
                fontsize=12, color='red', fontweight='bold', ha='center')
    
    # Work
    ax.annotate('W', xy=(9, 5.5), xytext=(10.5, 6.5),
                arrowprops=dict(arrowstyle='->', color='green', lw=2),
                fontsize=12, color='green', fontweight='bold')
    
    ax.set_title('Open System (Mass + Energy cross boundary)', fontsize=12, fontweight='bold')
    plt.tight_layout()
    plt.savefig('/projects/sandbox/diagrams/open_system.png', dpi=150, bbox_inches='tight')
    plt.close()


def create_carnot_cycle_diagram():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 4.5))
    
    # P-V diagram
    V = np.linspace(1, 5, 100)
    # Isothermal expansion (1-2) T_H
    P_12 = 8 / V[:60]
    V_12 = V[:60]
    # Adiabatic expansion (2-3)
    V_23 = np.linspace(V_12[-1], 4.5, 40)
    P_23 = P_12[-1] * (V_12[-1]/V_23)**1.4
    # Isothermal compression (3-4) T_L
    V_34 = np.linspace(V_23[-1], 2.5, 60)
    P_34 = P_23[-1] * V_23[-1] / V_34
    # Adiabatic compression (4-1)
    V_41 = np.linspace(V_34[-1], V_12[0], 40)
    P_41 = P_34[-1] * (V_34[-1]/V_41)**1.4
    
    ax1.plot(V_12, P_12, 'r-', linewidth=2, label='1-2: Isothermal Exp.')
    ax1.plot(V_23, P_23, 'b-', linewidth=2, label='2-3: Adiabatic Exp.')
    ax1.plot(V_34, P_34, 'g-', linewidth=2, label='3-4: Isothermal Comp.')
    ax1.plot(V_41, P_41, 'm-', linewidth=2, label='4-1: Adiabatic Comp.')
    
    ax1.plot(V_12[0], P_12[0], 'ko', markersize=8)
    ax1.plot(V_12[-1], P_12[-1], 'ko', markersize=8)
    ax1.plot(V_23[-1], P_23[-1], 'ko', markersize=8)
    ax1.plot(V_34[-1], P_34[-1], 'ko', markersize=8)
    
    ax1.annotate('1', (V_12[0], P_12[0]), textcoords="offset points", xytext=(-15,5), fontsize=12, fontweight='bold')
    ax1.annotate('2', (V_12[-1], P_12[-1]), textcoords="offset points", xytext=(5,5), fontsize=12, fontweight='bold')
    ax1.annotate('3', (V_23[-1], P_23[-1]), textcoords="offset points", xytext=(5,-15), fontsize=12, fontweight='bold')
    ax1.annotate('4', (V_34[-1], P_34[-1]), textcoords="offset points", xytext=(-15,-10), fontsize=12, fontweight='bold')
    
    ax1.set_xlabel('Volume (V)', fontsize=11)
    ax1.set_ylabel('Pressure (P)', fontsize=11)
    ax1.set_title('Carnot Cycle - P-V Diagram', fontsize=12, fontweight='bold')
    ax1.legend(fontsize=9, loc='upper right')
    ax1.grid(True, alpha=0.3)
    
    # T-S diagram
    S = np.array([1, 3, 3, 1, 1])
    T = np.array([600, 600, 300, 300, 600])
    ax2.plot(S, T, 'b-', linewidth=2.5)
    ax2.fill(S, T, alpha=0.2, color='orange')
    
    ax2.plot([1, 3, 3, 1], [600, 600, 300, 300], 'ko', markersize=8)
    ax2.annotate('1', (1, 600), textcoords="offset points", xytext=(-15,5), fontsize=12, fontweight='bold')
    ax2.annotate('2', (3, 600), textcoords="offset points", xytext=(5,5), fontsize=12, fontweight='bold')
    ax2.annotate('3', (3, 300), textcoords="offset points", xytext=(5,-15), fontsize=12, fontweight='bold')
    ax2.annotate('4', (1, 300), textcoords="offset points", xytext=(-15,-10), fontsize=12, fontweight='bold')
    
    ax2.text(2, 450, 'W_net\n(Area)', ha='center', va='center', fontsize=11, fontweight='bold', color='darkorange')
    ax2.axhline(y=600, color='red', linestyle='--', alpha=0.5, label='T_H')
    ax2.axhline(y=300, color='blue', linestyle='--', alpha=0.5, label='T_L')
    
    ax2.set_xlabel('Entropy (S)', fontsize=11)
    ax2.set_ylabel('Temperature (T)', fontsize=11)
    ax2.set_title('Carnot Cycle - T-S Diagram', fontsize=12, fontweight='bold')
    ax2.legend(fontsize=10)
    ax2.grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.savefig('/projects/sandbox/diagrams/carnot_cycle.png', dpi=150, bbox_inches='tight')
    plt.close()


def create_conduction_diagrams():
    # Composite wall diagram
    fig, ax = plt.subplots(1, 1, figsize=(8, 5))
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 8)
    ax.axis('off')
    
    # Draw walls
    colors_wall = ['#ffcdd2', '#c8e6c9', '#bbdefb']
    labels = ['Wall 1\nk₁, L₁', 'Wall 2\nk₂, L₂', 'Wall 3\nk₃, L₃']
    x_positions = [2, 4.5, 7]
    widths = [2, 2.5, 2]
    
    for i, (x, w, c, l) in enumerate(zip(x_positions, widths, colors_wall, labels)):
        rect = mpatches.FancyBboxPatch((x, 1), w, 6, boxstyle="square",
                                         facecolor=c, edgecolor='black', linewidth=1.5)
        ax.add_patch(rect)
        ax.text(x + w/2, 4, l, ha='center', va='center', fontsize=11, fontweight='bold')
    
    # Temperature labels
    ax.text(1.5, 7.5, 'T₁ (Hot)', ha='center', fontsize=11, color='red', fontweight='bold')
    ax.text(10.5, 7.5, 'T₄ (Cold)', ha='center', fontsize=11, color='blue', fontweight='bold')
    
    # Convection boundaries
    ax.annotate('', xy=(2, 4), xytext=(0.5, 4),
                arrowprops=dict(arrowstyle='->', color='red', lw=2))
    ax.text(0.5, 5, 'h₁\n(Conv.)', ha='center', fontsize=9, color='red')
    
    ax.annotate('', xy=(11, 4), xytext=(9, 4),
                arrowprops=dict(arrowstyle='->', color='blue', lw=2))
    ax.text(10.5, 5, 'h₂\n(Conv.)', ha='center', fontsize=9, color='blue')
    
    # Heat flow arrow
    ax.annotate('Q (Heat Flow)', xy=(9.5, 1.5), xytext=(2, 1.5),
                arrowprops=dict(arrowstyle='->', color='darkred', lw=2.5),
                fontsize=11, color='darkred', fontweight='bold', va='center')
    
    ax.set_title('Heat Transfer Through Composite Wall', fontsize=13, fontweight='bold', pad=10)
    plt.tight_layout()
    plt.savefig('/projects/sandbox/diagrams/composite_wall.png', dpi=150, bbox_inches='tight')
    plt.close()

def create_cylinder_conduction_diagram():
    fig, ax = plt.subplots(1, 1, figsize=(6, 6))
    ax.set_xlim(-4, 4)
    ax.set_ylim(-4, 4)
    ax.set_aspect('equal')
    ax.axis('off')
    
    # Concentric circles
    circle1 = plt.Circle((0, 0), 1, fill=True, facecolor='#ffcdd2', edgecolor='red', linewidth=2)
    circle2 = plt.Circle((0, 0), 2, fill=True, facecolor='#fff9c4', edgecolor='orange', linewidth=2)
    circle3 = plt.Circle((0, 0), 3, fill=True, facecolor='#e3f2fd', edgecolor='blue', linewidth=2)
    
    ax.add_patch(circle3)
    ax.add_patch(circle2)
    ax.add_patch(circle1)
    
    ax.text(0, 0, 'r₁\nT₁', ha='center', va='center', fontsize=11, fontweight='bold', color='red')
    ax.text(1.5, 1.2, 'k₁', ha='center', fontsize=10, fontweight='bold')
    ax.text(2.5, 2.2, 'k₂', ha='center', fontsize=10, fontweight='bold')
    
    # Radius labels
    ax.annotate('', xy=(2, 0), xytext=(0, 0),
                arrowprops=dict(arrowstyle='<->', color='black', lw=1.5))
    ax.text(1, -0.4, 'r₂', ha='center', fontsize=10)
    
    ax.annotate('', xy=(3, 0), xytext=(0, 0),
                arrowprops=dict(arrowstyle='<->', color='black', lw=1.5))
    ax.text(1.5, 0.4, 'r₃', ha='center', fontsize=10)
    
    ax.text(0, -3.7, 'T₃ (outer surface)', ha='center', fontsize=10, color='blue', fontweight='bold')
    ax.set_title('Composite Cylinder - Radial Conduction', fontsize=12, fontweight='bold')
    plt.tight_layout()
    plt.savefig('/projects/sandbox/diagrams/cylinder_conduction.png', dpi=150, bbox_inches='tight')
    plt.close()


def create_boundary_layer_diagram():
    fig, ax = plt.subplots(1, 1, figsize=(8, 5))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 6)
    ax.axis('off')
    
    # Flat plate
    ax.plot([1, 9], [1.5, 1.5], 'k-', linewidth=3)
    ax.fill_between([1, 9], [1.3, 1.3], [1.5, 1.5], color='grey', alpha=0.8)
    ax.text(5, 1, 'FLAT PLATE (Ts)', ha='center', fontsize=11, fontweight='bold')
    
    # Boundary layer (velocity)
    x = np.linspace(1, 9, 50)
    y_bl = 1.5 + 0.8 * np.sqrt((x - 1) / 8)
    ax.plot(x, y_bl, 'b-', linewidth=2, label='Velocity B.L. (δ)')
    ax.fill_between(x, 1.5, y_bl, alpha=0.1, color='blue')
    
    # Thermal boundary layer
    y_tbl = 1.5 + 0.6 * np.sqrt((x - 1) / 8)
    ax.plot(x, y_tbl, 'r--', linewidth=2, label='Thermal B.L. (δt)')
    
    # Free stream
    ax.annotate('', xy=(2, 4.5), xytext=(0.5, 4.5),
                arrowprops=dict(arrowstyle='->', color='darkblue', lw=2))
    ax.text(0.5, 5, 'U∞, T∞\n(Free stream)', ha='center', fontsize=10, color='darkblue', fontweight='bold')
    
    # Velocity profile arrows
    for xi in [3, 5, 7]:
        idx = int((xi - 1) / 8 * 49)
        y_top = y_bl[idx]
        n_arrows = 4
        for j in range(1, n_arrows + 1):
            y_pos = 1.5 + (y_top - 1.5) * j / n_arrows
            length = 0.3 * (j / n_arrows)
            ax.annotate('', xy=(xi + length, y_pos), xytext=(xi, y_pos),
                       arrowprops=dict(arrowstyle='->', color='green', lw=1))
    
    # Labels
    ax.annotate('δ (Velocity\nBoundary Layer)', xy=(8, y_bl[40]), xytext=(8.5, 4),
                arrowprops=dict(arrowstyle='->', color='blue', lw=1.5),
                fontsize=9, color='blue', fontweight='bold')
    
    ax.text(5, 5.5, 'Laminar → Transition → Turbulent', ha='center', fontsize=11, 
            fontweight='bold', color='purple')
    
    ax.legend(loc='upper left', fontsize=10)
    ax.set_title('Hydrodynamic & Thermal Boundary Layer on Flat Plate', fontsize=12, fontweight='bold')
    plt.tight_layout()
    plt.savefig('/projects/sandbox/diagrams/boundary_layer.png', dpi=150, bbox_inches='tight')
    plt.close()

def create_natural_convection_diagram():
    fig, ax = plt.subplots(1, 1, figsize=(6, 5))
    ax.set_xlim(0, 8)
    ax.set_ylim(0, 8)
    ax.axis('off')
    
    # Hot vertical plate
    ax.plot([2, 2], [1, 7], 'r-', linewidth=4)
    ax.text(1.5, 4, 'Hot\nPlate\nTs', ha='center', va='center', fontsize=10, 
            fontweight='bold', color='red')
    
    # Rising air currents
    for y in np.linspace(2, 6, 5):
        ax.annotate('', xy=(3.5, y + 0.8), xytext=(2.5, y),
                   arrowprops=dict(arrowstyle='->', color='orange', lw=1.5))
    
    # Boundary layer shape
    y_pts = np.linspace(1, 7, 50)
    x_bl = 2 + 0.5 * ((y_pts - 1) / 6) ** 0.5
    ax.plot(x_bl, y_pts, 'b--', linewidth=2)
    
    ax.text(4, 4, 'Buoyancy-driven\nflow (natural\nconvection)', ha='center', 
            fontsize=10, color='darkorange', fontweight='bold')
    ax.text(6, 2, 'T∞ < Ts\n(Surrounding\ncool fluid)', ha='center', 
            fontsize=10, color='blue')
    
    ax.set_title('Natural Convection on Vertical Plate', fontsize=12, fontweight='bold')
    plt.tight_layout()
    plt.savefig('/projects/sandbox/diagrams/natural_convection.png', dpi=150, bbox_inches='tight')
    plt.close()


def create_radiation_diagram():
    fig, ax = plt.subplots(1, 1, figsize=(7, 5))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 7)
    ax.axis('off')
    
    # Two surfaces
    rect1 = mpatches.FancyBboxPatch((1, 1), 2.5, 5, boxstyle="round,pad=0.1",
                                      facecolor='#ffcdd2', edgecolor='red', linewidth=2)
    rect2 = mpatches.FancyBboxPatch((6.5, 1), 2.5, 5, boxstyle="round,pad=0.1",
                                      facecolor='#bbdefb', edgecolor='blue', linewidth=2)
    ax.add_patch(rect1)
    ax.add_patch(rect2)
    
    ax.text(2.25, 3.5, 'Surface 1\nT₁, ε₁, A₁', ha='center', va='center',
            fontsize=11, fontweight='bold', color='darkred')
    ax.text(7.75, 3.5, 'Surface 2\nT₂, ε₂, A₂', ha='center', va='center',
            fontsize=11, fontweight='bold', color='darkblue')
    
    # Radiation exchange arrows
    ax.annotate('', xy=(6.3, 4.5), xytext=(3.7, 4.5),
                arrowprops=dict(arrowstyle='->', color='red', lw=2, 
                              connectionstyle='arc3,rad=0.2'))
    ax.annotate('', xy=(3.7, 2.5), xytext=(6.3, 2.5),
                arrowprops=dict(arrowstyle='->', color='blue', lw=2,
                              connectionstyle='arc3,rad=0.2'))
    
    ax.text(5, 5.5, 'Q₁→₂', ha='center', fontsize=11, color='red', fontweight='bold')
    ax.text(5, 1.5, 'Q₂→₁', ha='center', fontsize=11, color='blue', fontweight='bold')
    
    # Wavy lines for radiation
    x_wave = np.linspace(3.7, 6.3, 50)
    y_wave = 3.5 + 0.15 * np.sin(15 * (x_wave - 3.7))
    ax.plot(x_wave, y_wave, 'orange', linewidth=1.5, alpha=0.7)
    
    ax.set_title('Radiation Heat Exchange Between Two Surfaces', fontsize=12, fontweight='bold')
    plt.tight_layout()
    plt.savefig('/projects/sandbox/diagrams/radiation_exchange.png', dpi=150, bbox_inches='tight')
    plt.close()

def create_radiation_shield_diagram():
    fig, ax = plt.subplots(1, 1, figsize=(8, 4))
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 6)
    ax.axis('off')
    
    # Surface 1
    ax.plot([1, 1], [1, 5], 'r-', linewidth=4)
    ax.text(0.5, 3, 'T₁\nε₁', ha='center', fontsize=10, fontweight='bold', color='red')
    
    # Shield
    ax.plot([5.5, 5.5], [1.2, 4.8], 'g-', linewidth=3)
    ax.plot([6, 6], [1.2, 4.8], 'g-', linewidth=3)
    ax.text(5.75, 0.5, 'Shield\nε₃', ha='center', fontsize=10, fontweight='bold', color='green')
    
    # Surface 2
    ax.plot([10.5, 10.5], [1, 5], 'b-', linewidth=4)
    ax.text(11, 3, 'T₂\nε₂', ha='center', fontsize=10, fontweight='bold', color='blue')
    
    # Arrows
    ax.annotate('', xy=(5.2, 3.5), xytext=(1.3, 3.5),
                arrowprops=dict(arrowstyle='->', color='orange', lw=2))
    ax.annotate('', xy=(10.2, 3.5), xytext=(6.3, 3.5),
                arrowprops=dict(arrowstyle='->', color='orange', lw=2))
    
    ax.text(3, 4.5, 'Q₁→shield', fontsize=9, color='orange', fontweight='bold')
    ax.text(8, 4.5, 'Q_shield→₂', fontsize=9, color='orange', fontweight='bold')
    
    ax.set_title('Radiation Shield Between Two Parallel Plates', fontsize=12, fontweight='bold')
    plt.tight_layout()
    plt.savefig('/projects/sandbox/diagrams/radiation_shield.png', dpi=150, bbox_inches='tight')
    plt.close()

def create_fin_diagram():
    fig, ax = plt.subplots(1, 1, figsize=(7, 4))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 6)
    ax.axis('off')
    
    # Base wall
    ax.fill_between([0.5, 1.5], [1], [5], color='#ffcdd2', alpha=0.8)
    ax.plot([1.5, 1.5], [1, 5], 'k-', linewidth=2)
    ax.text(1, 5.3, 'Base\nT_b', ha='center', fontsize=9, fontweight='bold', color='red')
    
    # Fin
    fin_x = [1.5, 8, 8, 1.5]
    fin_y = [2.5, 2.8, 3.2, 3.5]
    ax.fill(fin_x, fin_y, color='#c8e6c9', alpha=0.8)
    ax.plot(fin_x + [fin_x[0]], fin_y + [fin_y[0]], 'k-', linewidth=1.5)
    ax.text(5, 3, 'FIN (k, P, A_c)', ha='center', va='center', fontsize=10, fontweight='bold')
    
    # Heat dissipation arrows
    for x in [3, 5, 7]:
        ax.annotate('', xy=(x, 4.2), xytext=(x, 3.5),
                   arrowprops=dict(arrowstyle='->', color='orange', lw=1.5))
        ax.annotate('', xy=(x, 2.0), xytext=(x, 2.7),
                   arrowprops=dict(arrowstyle='->', color='orange', lw=1.5))
    
    ax.text(8.5, 3, 'Tip\nT_L', ha='center', fontsize=9, fontweight='bold', color='blue')
    ax.text(5, 5, 'h, T∞ (surrounding fluid)', ha='center', fontsize=10, color='blue')
    ax.text(5, 1.2, 'L (length of fin)', ha='center', fontsize=10)
    
    ax.annotate('', xy=(8, 1.5), xytext=(1.5, 1.5),
                arrowprops=dict(arrowstyle='<->', color='black', lw=1.5))
    
    ax.set_title('Extended Surface (Fin) - Heat Dissipation', fontsize=12, fontweight='bold')
    plt.tight_layout()
    plt.savefig('/projects/sandbox/diagrams/fin.png', dpi=150, bbox_inches='tight')
    plt.close()


def create_sfee_diagram():
    fig, ax = plt.subplots(1, 1, figsize=(8, 5))
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 8)
    ax.axis('off')
    
    # Control volume box
    rect = mpatches.FancyBboxPatch((3, 2), 6, 4, boxstyle="round,pad=0.3",
                                     facecolor='#e8f5e9', edgecolor='#2e7d32', linewidth=2)
    ax.add_patch(rect)
    ax.text(6, 4, 'STEADY FLOW\nDEVICE\n(Turbine/Pump/\nCompressor)', ha='center', va='center',
            fontsize=11, fontweight='bold', color='#1b5e20')
    
    # Inlet
    ax.annotate('', xy=(3, 4), xytext=(0.5, 4),
                arrowprops=dict(arrowstyle='->', color='blue', lw=2.5))
    ax.text(1.5, 5.5, 'Inlet (1)\nP₁, V₁, T₁\nC₁, Z₁', ha='center', fontsize=9, color='blue', fontweight='bold')
    
    # Outlet
    ax.annotate('', xy=(11.5, 4), xytext=(9, 4),
                arrowprops=dict(arrowstyle='->', color='red', lw=2.5))
    ax.text(10.5, 5.5, 'Outlet (2)\nP₂, V₂, T₂\nC₂, Z₂', ha='center', fontsize=9, color='red', fontweight='bold')
    
    # Q and W
    ax.annotate('Q (Heat)', xy=(6, 6), xytext=(6, 7.5),
                arrowprops=dict(arrowstyle='->', color='orange', lw=2),
                fontsize=10, color='orange', fontweight='bold', ha='center')
    ax.annotate('W (Work)', xy=(9, 6), xytext=(10, 7.5),
                arrowprops=dict(arrowstyle='<-', color='green', lw=2),
                fontsize=10, color='green', fontweight='bold', ha='center')
    
    ax.set_title('Steady Flow Energy Equation (SFEE) - Control Volume', fontsize=12, fontweight='bold')
    plt.tight_layout()
    plt.savefig('/projects/sandbox/diagrams/sfee.png', dpi=150, bbox_inches='tight')
    plt.close()

# Generate all diagrams
def generate_all_diagrams():
    create_closed_system_diagram()
    create_open_system_diagram()
    create_carnot_cycle_diagram()
    create_conduction_diagrams()
    create_cylinder_conduction_diagram()
    create_boundary_layer_diagram()
    create_natural_convection_diagram()
    create_radiation_diagram()
    create_radiation_shield_diagram()
    create_fin_diagram()
    create_sfee_diagram()
    print("All diagrams generated successfully!")


# ==================== UNIT I CONTENT ====================
def build_unit1(styles):
    content = []
    
    content.append(PageBreak())
    content.append(Paragraph("UNIT I: Basic Concepts and First Law of Thermodynamics", styles['UnitTitle']))
    content.append(Spacer(1, 12))
    
    # 1.1 Thermodynamic Systems
    content.append(Paragraph("1.1 Thermodynamic Systems", styles['TopicTitle']))
    content.append(Paragraph(
        "A <b>thermodynamic system</b> is a definite quantity of matter or a region in space upon which "
        "attention is focused for study. Everything outside the system is called the <b>surroundings</b>. "
        "The real or imaginary surface that separates the system from surroundings is the <b>boundary</b>.",
        styles['BodyText2']))
    
    content.append(Paragraph("Types of Systems:", styles['SubTopic']))
    
    data = [
        ['Type', 'Mass Transfer', 'Energy Transfer', 'Example'],
        ['Closed System', 'No', 'Yes (Q, W)', 'Gas in piston-cylinder'],
        ['Open System', 'Yes', 'Yes (Q, W)', 'Turbine, Compressor'],
        ['Isolated System', 'No', 'No', 'Thermos flask'],
    ]
    t = Table(data, colWidths=[3*cm, 3*cm, 3.5*cm, 4*cm])
    t.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), HexColor('#1a237e')),
        ('TEXTCOLOR', (0, 0), (-1, 0), white),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, -1), 10),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('GRID', (0, 0), (-1, -1), 1, black),
        ('BACKGROUND', (0, 1), (-1, -1), HexColor('#f5f5f5')),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('TOPPADDING', (0, 0), (-1, -1), 6),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
    ]))
    content.append(t)
    content.append(Spacer(1, 10))
    
    # Diagrams
    try:
        content.append(Image('/projects/sandbox/diagrams/closed_system.png', width=14*cm, height=9*cm))
        content.append(Spacer(1, 10))
        content.append(Image('/projects/sandbox/diagrams/open_system.png', width=14*cm, height=9*cm))
    except:
        pass
    
    return content


def build_unit1_continued(styles):
    content = []
    
    # 1.2 Continuum
    content.append(Paragraph("1.2 Concept of Continuum", styles['TopicTitle']))
    content.append(Paragraph(
        "The <b>continuum</b> assumption treats matter as continuous rather than made up of discrete molecules. "
        "This is valid when the mean free path of molecules is much smaller than the characteristic dimension "
        "of the system. It allows us to define properties like pressure, temperature, and density at a point.",
        styles['BodyText2']))
    content.append(Paragraph(
        "NOTE: Continuum breaks down at very low pressures (vacuum) or very high altitudes where "
        "molecular spacing becomes large compared to system dimensions.",
        styles['Note']))
    
    # 1.3 Basic Definitions
    content.append(Paragraph("1.3 Basic Definitions and Properties", styles['TopicTitle']))
    
    content.append(Paragraph("<b>Intensive Properties:</b> Independent of mass (e.g., Temperature, Pressure, Density)", styles['BodyText2']))
    content.append(Paragraph("<b>Extensive Properties:</b> Depend on mass (e.g., Volume, Energy, Entropy)", styles['BodyText2']))
    content.append(Paragraph("<b>State:</b> The condition of a system described by its properties.", styles['BodyText2']))
    content.append(Paragraph("<b>Process:</b> Change from one state to another (isobaric, isochoric, isothermal, adiabatic).", styles['BodyText2']))
    content.append(Paragraph("<b>Cycle:</b> A series of processes that returns the system to its initial state.", styles['BodyText2']))
    content.append(Paragraph("<b>Equilibrium:</b> A state where no unbalanced forces/potentials exist (thermal, mechanical, chemical).", styles['BodyText2']))
    
    # 1.4 Heat and Work
    content.append(Paragraph("1.4 Heat and Work", styles['TopicTitle']))
    content.append(Paragraph(
        "<b>Heat (Q):</b> Energy transfer due to temperature difference. It is a path function (not a property). "
        "Convention: Q is positive when heat is added TO the system.",
        styles['BodyText2']))
    content.append(Paragraph(
        "<b>Work (W):</b> Energy transfer due to force acting through a distance. It is also a path function. "
        "Convention: W is positive when work is done BY the system.",
        styles['BodyText2']))
    
    content.append(Paragraph("Work in various processes:", styles['SubTopic']))
    content.append(Paragraph("W = integral(P dV) for a quasi-static process", styles['Formula']))
    
    data = [
        ['Process', 'Condition', 'Work Done (W)'],
        ['Isobaric (P=const)', 'P = constant', 'W = P(V₂ - V₁)'],
        ['Isochoric (V=const)', 'V = constant', 'W = 0'],
        ['Isothermal (T=const)', 'PV = constant', 'W = P₁V₁ ln(V₂/V₁)'],
        ['Adiabatic (Q=0)', 'PVᵞ = constant', 'W = (P₁V₁-P₂V₂)/(γ-1)'],
        ['Polytropic', 'PVⁿ = constant', 'W = (P₁V₁-P₂V₂)/(n-1)'],
    ]
    t = Table(data, colWidths=[4*cm, 3.5*cm, 5.5*cm])
    t.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), HexColor('#283593')),
        ('TEXTCOLOR', (0, 0), (-1, 0), white),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, -1), 10),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('GRID', (0, 0), (-1, -1), 1, black),
        ('BACKGROUND', (0, 1), (-1, -1), HexColor('#e8eaf6')),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('TOPPADDING', (0, 0), (-1, -1), 6),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
    ]))
    content.append(t)
    content.append(Spacer(1, 12))
    
    return content


def build_unit1_zeroth_law(styles):
    content = []
    
    # 1.5 Zeroth Law
    content.append(Paragraph("1.5 Zeroth Law of Thermodynamics", styles['TopicTitle']))
    content.append(Paragraph(
        "If two systems are each in thermal equilibrium with a third system, then they are in thermal "
        "equilibrium with each other. This law forms the basis for temperature measurement.",
        styles['BodyText2']))
    content.append(Paragraph(
        "If T_A = T_C and T_B = T_C, then T_A = T_B",
        styles['Formula']))
    
    # 1.6 First Law
    content.append(Paragraph("1.6 First Law of Thermodynamics", styles['TopicTitle']))
    content.append(Paragraph(
        "The First Law is essentially the <b>Law of Conservation of Energy</b>. Energy can neither be created "
        "nor destroyed; it can only be transformed from one form to another.",
        styles['BodyText2']))
    
    content.append(Paragraph("For a Closed System (Non-flow process):", styles['SubTopic']))
    content.append(Paragraph("Q - W = ΔU = U₂ - U₁", styles['Formula']))
    content.append(Paragraph(
        "Where: Q = Heat added, W = Work done by system, ΔU = Change in internal energy", styles['BodyText2']))
    
    content.append(Paragraph("For a Cycle:", styles['SubTopic']))
    content.append(Paragraph("ΣQ = ΣW  (Net heat = Net work in a cycle)", styles['Formula']))
    
    # 1.7 SFEE
    content.append(Paragraph("1.7 Steady Flow Energy Equation (SFEE)", styles['TopicTitle']))
    content.append(Paragraph(
        "For an open system operating under steady-state conditions:", styles['BodyText2']))
    content.append(Paragraph(
        "Q - W = (h₂ - h₁) + (C₂²-C₁²)/2 + g(Z₂-Z₁)", styles['Formula']))
    content.append(Paragraph(
        "Where:<br/>"
        "• Q = Heat transfer per unit mass (J/kg)<br/>"
        "• W = Shaft work per unit mass (J/kg)<br/>"
        "• h = Specific enthalpy (J/kg)<br/>"
        "• C = Velocity (m/s)<br/>"
        "• Z = Elevation (m)<br/>"
        "• g = Gravitational acceleration (9.81 m/s²)",
        styles['BodyText2']))
    
    try:
        content.append(Image('/projects/sandbox/diagrams/sfee.png', width=14*cm, height=9*cm))
    except:
        pass
    
    content.append(Paragraph(
        "NOTE: For many devices, simplifications apply:<br/>"
        "• Turbine/Compressor: KE and PE changes negligible → Q - W = h₂ - h₁<br/>"
        "• Nozzle/Diffuser: W = 0, Q ≈ 0 → h₁ + C₁²/2 = h₂ + C₂²/2<br/>"
        "• Boiler/Condenser: W = 0, KE & PE negligible → Q = h₂ - h₁<br/>"
        "• Throttling: Q = W = 0, KE & PE negligible → h₁ = h₂",
        styles['Note']))
    
    return content


def build_unit1_examples(styles):
    content = []
    
    # Example Problem 1
    content.append(Paragraph("SOLVED EXAMPLE 1: First Law - Closed System", styles['ExampleTitle']))
    content.append(Paragraph(
        "<b>Problem:</b> A gas in a piston-cylinder receives 500 kJ of heat. During the process, "
        "the gas expands and does 200 kJ of work. Find the change in internal energy.",
        styles['Example']))
    content.append(Paragraph(
        "<b>Solution:</b><br/>"
        "Given: Q = +500 kJ (heat added), W = +200 kJ (work done by system)<br/>"
        "Using First Law: Q - W = ΔU<br/>"
        "ΔU = 500 - 200 = <b>300 kJ</b><br/>"
        "The internal energy increases by 300 kJ.",
        styles['Example']))
    
    # Example 2
    content.append(Paragraph("SOLVED EXAMPLE 2: Work in Isothermal Process", styles['ExampleTitle']))
    content.append(Paragraph(
        "<b>Problem:</b> Air at 100 kPa and 0.5 m³ is compressed isothermally to 0.1 m³. "
        "Find the work done on the air.",
        styles['Example']))
    content.append(Paragraph(
        "<b>Solution:</b><br/>"
        "Given: P₁ = 100 kPa, V₁ = 0.5 m³, V₂ = 0.1 m³<br/>"
        "For isothermal process: W = P₁V₁ × ln(V₂/V₁)<br/>"
        "W = 100 × 0.5 × ln(0.1/0.5)<br/>"
        "W = 50 × ln(0.2)<br/>"
        "W = 50 × (-1.6094)<br/>"
        "W = <b>-80.47 kJ</b><br/>"
        "Negative sign indicates work is done ON the system (compression).",
        styles['Example']))
    
    # Example 3 - SFEE
    content.append(Paragraph("SOLVED EXAMPLE 3: SFEE Application - Turbine", styles['ExampleTitle']))
    content.append(Paragraph(
        "<b>Problem:</b> Steam enters a turbine at h₁ = 3200 kJ/kg with velocity C₁ = 50 m/s "
        "and leaves at h₂ = 2600 kJ/kg with C₂ = 120 m/s. Heat loss = 10 kJ/kg. "
        "Find the power output for a mass flow rate of 5 kg/s.",
        styles['Example']))
    content.append(Paragraph(
        "<b>Solution:</b><br/>"
        "SFEE: Q - W = (h₂ - h₁) + (C₂² - C₁²)/2  [neglecting PE change]<br/>"
        "Q = -10 kJ/kg (heat loss, so negative)<br/>"
        "-10 - W = (2600 - 3200) + (120² - 50²)/(2×1000)<br/>"
        "-10 - W = -600 + (14400 - 2500)/2000<br/>"
        "-10 - W = -600 + 5.95<br/>"
        "-10 - W = -594.05<br/>"
        "W = -10 + 594.05 = <b>584.05 kJ/kg</b><br/>"
        "Power = m_dot × W = 5 × 584.05 = <b>2920.25 kW</b>",
        styles['Example']))
    
    # Questions
    content.append(Paragraph("POSSIBLE EXAM QUESTIONS - Unit I", styles['QuestionTitle']))
    questions = [
        "1. Define thermodynamic system, surroundings, and boundary. Classify systems with examples.",
        "2. Explain the concept of continuum. When does it break down?",
        "3. Distinguish between intensive and extensive properties with examples.",
        "4. State and explain the Zeroth Law of Thermodynamics.",
        "5. State the First Law for (a) a closed system (b) a cycle. Derive the expressions.",
        "6. Derive the expression for work done in isothermal, adiabatic, and polytropic processes.",
        "7. Derive the Steady Flow Energy Equation (SFEE) from first principles.",
        "8. Apply SFEE to (a) Turbine (b) Nozzle (c) Compressor (d) Throttling valve.",
        "9. A gas undergoes a cycle: Process 1-2 (const V): Q = 200 kJ; Process 2-3 (const P): Q = -100 kJ, W = -50 kJ; Process 3-1: W = 100 kJ. Find Q for process 3-1.",
        "10. Steam enters a turbine at 3 MPa, 400°C with negligible velocity. Exit: 50 kPa, 100°C, 180 m/s. Heat loss = 25 kJ/kg. Find work output per kg.",
    ]
    for q in questions:
        content.append(Paragraph(q, styles['Question']))
    
    return content


# ==================== UNIT II CONTENT ====================
def build_unit2(styles):
    content = []
    
    content.append(PageBreak())
    content.append(Paragraph("UNIT II: Second Law of Thermodynamics", styles['UnitTitle']))
    content.append(Spacer(1, 12))
    
    # 2.1 Statements
    content.append(Paragraph("2.1 Statements of the Second Law", styles['TopicTitle']))
    
    content.append(Paragraph("<b>Kelvin-Planck Statement:</b>", styles['SubTopic']))
    content.append(Paragraph(
        "It is impossible to construct a device that operates in a cycle and produces no effect other than "
        "the transfer of heat from a single thermal reservoir and the production of an equal amount of work. "
        "In simple words: <b>No heat engine can have 100% efficiency.</b>",
        styles['BodyText2']))
    
    content.append(Paragraph("<b>Clausius Statement:</b>", styles['SubTopic']))
    content.append(Paragraph(
        "It is impossible to construct a device that operates in a cycle and produces no effect other than "
        "the transfer of heat from a cooler body to a hotter body. "
        "In simple words: <b>Heat cannot flow from cold to hot without external work.</b>",
        styles['BodyText2']))
    
    content.append(Paragraph(
        "NOTE: Both statements are equivalent. Violation of one implies violation of the other.",
        styles['Note']))
    
    # 2.2 Reversibility
    content.append(Paragraph("2.2 Reversible and Irreversible Processes", styles['TopicTitle']))
    content.append(Paragraph(
        "A <b>reversible process</b> is one that can be reversed without leaving any trace on the surroundings. "
        "Both the system and surroundings return to their original states.",
        styles['BodyText2']))
    
    content.append(Paragraph("<b>Conditions for Reversibility:</b>", styles['SubTopic']))
    content.append(Paragraph(
        "• Process must be quasi-static (infinitely slow)<br/>"
        "• No friction or dissipative effects<br/>"
        "• No heat transfer across a finite temperature difference<br/>"
        "• No mixing of different substances<br/>"
        "• No free expansion",
        styles['BodyText2']))
    
    content.append(Paragraph("<b>Causes of Irreversibility:</b>", styles['SubTopic']))
    data = [
        ['Internal Irreversibilities', 'External Irreversibilities'],
        ['Friction', 'Heat transfer through finite ΔT'],
        ['Unrestrained expansion', 'Mixing of substances'],
        ['Mixing of non-identical gases', 'Chemical reactions'],
        ['Inelastic deformation', 'Electrical resistance'],
    ]
    t = Table(data, colWidths=[7*cm, 7*cm])
    t.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), HexColor('#4a148c')),
        ('TEXTCOLOR', (0, 0), (-1, 0), white),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, -1), 10),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('GRID', (0, 0), (-1, -1), 1, black),
        ('BACKGROUND', (0, 1), (-1, -1), HexColor('#f3e5f5')),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('TOPPADDING', (0, 0), (-1, -1), 6),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
    ]))
    content.append(t)
    content.append(Spacer(1, 12))
    
    return content


def build_unit2_carnot(styles):
    content = []
    
    # 2.3 Carnot Cycle
    content.append(Paragraph("2.3 Carnot Cycle", styles['TopicTitle']))
    content.append(Paragraph(
        "The Carnot cycle is the most efficient cycle possible between two thermal reservoirs. "
        "It consists of four reversible processes:",
        styles['BodyText2']))
    
    data = [
        ['Process', 'Type', 'Description'],
        ['1 → 2', 'Reversible Isothermal Expansion', 'Heat Q_H absorbed from hot reservoir at T_H'],
        ['2 → 3', 'Reversible Adiabatic Expansion', 'Temperature drops from T_H to T_L, no heat transfer'],
        ['3 → 4', 'Reversible Isothermal Compression', 'Heat Q_L rejected to cold reservoir at T_L'],
        ['4 → 1', 'Reversible Adiabatic Compression', 'Temperature rises from T_L to T_H, no heat transfer'],
    ]
    t = Table(data, colWidths=[2*cm, 5.5*cm, 7*cm])
    t.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), HexColor('#1a237e')),
        ('TEXTCOLOR', (0, 0), (-1, 0), white),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, -1), 10),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('GRID', (0, 0), (-1, -1), 1, black),
        ('BACKGROUND', (0, 1), (-1, -1), HexColor('#e8eaf6')),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('TOPPADDING', (0, 0), (-1, -1), 6),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
    ]))
    content.append(t)
    content.append(Spacer(1, 10))
    
    try:
        content.append(Image('/projects/sandbox/diagrams/carnot_cycle.png', width=16*cm, height=7.5*cm))
    except:
        pass
    content.append(Spacer(1, 10))
    
    content.append(Paragraph("Carnot Efficiency:", styles['SubTopic']))
    content.append(Paragraph(
        "η_Carnot = 1 - (T_L / T_H) = (T_H - T_L) / T_H", styles['Formula']))
    content.append(Paragraph(
        "Where T_H and T_L are ABSOLUTE temperatures (in Kelvin).<br/>"
        "Also: η = W_net / Q_H = (Q_H - Q_L) / Q_H",
        styles['BodyText2']))
    
    content.append(Paragraph(
        "NOTE: No real engine can be more efficient than a Carnot engine operating between the same "
        "temperature limits. This is the Carnot theorem.",
        styles['Note']))
    
    # 2.4 Reversed Carnot Cycle
    content.append(Paragraph("2.4 Reversed Carnot Cycle", styles['TopicTitle']))
    content.append(Paragraph(
        "When the Carnot cycle is reversed, it operates as a <b>refrigerator</b> or <b>heat pump</b>.",
        styles['BodyText2']))
    
    content.append(Paragraph("Coefficient of Performance (COP):", styles['SubTopic']))
    content.append(Paragraph(
        "COP_Refrigerator = Q_L / W_net = T_L / (T_H - T_L)", styles['Formula']))
    content.append(Paragraph(
        "COP_Heat Pump = Q_H / W_net = T_H / (T_H - T_L)", styles['Formula']))
    content.append(Paragraph(
        "Relationship: COP_HP = COP_Ref + 1", styles['Formula']))
    
    return content


def build_unit2_entropy(styles):
    content = []
    
    # 2.5 Thermodynamic Temperature Scale
    content.append(Paragraph("2.5 Thermodynamic Temperature Scale", styles['TopicTitle']))
    content.append(Paragraph(
        "The thermodynamic temperature scale is independent of the working substance. It is defined using "
        "the Carnot engine: Q_H/Q_L = T_H/T_L. The Kelvin scale is the thermodynamic temperature scale "
        "where the triple point of water is exactly 273.16 K.",
        styles['BodyText2']))
    content.append(Paragraph(
        "Q₁/Q₂ = T₁/T₂  (for reversible engines)", styles['Formula']))
    
    # 2.6 Entropy
    content.append(Paragraph("2.6 Entropy", styles['TopicTitle']))
    content.append(Paragraph(
        "<b>Entropy (S)</b> is a measure of molecular disorder or randomness of a system. It is a "
        "property (state function) introduced to quantify the Second Law mathematically.",
        styles['BodyText2']))
    
    content.append(Paragraph("Definition:", styles['SubTopic']))
    content.append(Paragraph(
        "dS = (δQ/T)_reversible", styles['Formula']))
    content.append(Paragraph(
        "For a process from state 1 to state 2:<br/>"
        "ΔS = S₂ - S₁ = ∫(δQ/T)_rev",
        styles['BodyText2']))
    
    content.append(Paragraph("Important Entropy Relations:", styles['SubTopic']))
    content.append(Paragraph(
        "• TdS = dU + PdV  (First TdS equation)<br/>"
        "• TdS = dH - VdP  (Second TdS equation)<br/>"
        "• For ideal gas: ΔS = Cv ln(T₂/T₁) + R ln(V₂/V₁)<br/>"
        "• For ideal gas: ΔS = Cp ln(T₂/T₁) - R ln(P₂/P₁)",
        styles['BodyText2']))
    
    content.append(Paragraph("Principle of Increase of Entropy:", styles['SubTopic']))
    content.append(Paragraph(
        "ΔS_universe = ΔS_system + ΔS_surroundings ≥ 0", styles['Formula']))
    content.append(Paragraph(
        "• = 0 for reversible processes<br/>"
        "• > 0 for irreversible processes<br/>"
        "The entropy of an isolated system always increases or remains constant.",
        styles['BodyText2']))
    
    # 2.7 Clausius Inequality
    content.append(Paragraph("2.7 Clausius Inequality", styles['TopicTitle']))
    content.append(Paragraph(
        "For any thermodynamic cycle:", styles['BodyText2']))
    content.append(Paragraph(
        "∮ (δQ/T) ≤ 0", styles['Formula']))
    content.append(Paragraph(
        "• = 0 for a reversible cycle<br/>"
        "• < 0 for an irreversible cycle<br/>"
        "• > 0 is impossible (violates Second Law)",
        styles['BodyText2']))
    
    return content


def build_unit2_examples(styles):
    content = []
    
    # Example 1
    content.append(Paragraph("SOLVED EXAMPLE 1: Carnot Efficiency", styles['ExampleTitle']))
    content.append(Paragraph(
        "<b>Problem:</b> A Carnot engine operates between a source at 800 K and a sink at 300 K. "
        "If the engine receives 2000 kJ of heat, find: (a) Efficiency (b) Work output (c) Heat rejected.",
        styles['Example']))
    content.append(Paragraph(
        "<b>Solution:</b><br/>"
        "Given: T_H = 800 K, T_L = 300 K, Q_H = 2000 kJ<br/><br/>"
        "(a) η = 1 - T_L/T_H = 1 - 300/800 = 1 - 0.375 = <b>0.625 or 62.5%</b><br/><br/>"
        "(b) W = η × Q_H = 0.625 × 2000 = <b>1250 kJ</b><br/><br/>"
        "(c) Q_L = Q_H - W = 2000 - 1250 = <b>750 kJ</b><br/>"
        "Verification: Q_H/Q_L = T_H/T_L → 2000/750 = 2.67 ≈ 800/300 = 2.67 ✓",
        styles['Example']))
    
    # Example 2
    content.append(Paragraph("SOLVED EXAMPLE 2: Reversed Carnot - Refrigerator", styles['ExampleTitle']))
    content.append(Paragraph(
        "<b>Problem:</b> A refrigerator maintains -5°C inside while rejecting heat to surroundings at 30°C. "
        "For 1 kW power input, find: (a) COP (b) Refrigerating capacity (c) Heat rejected.",
        styles['Example']))
    content.append(Paragraph(
        "<b>Solution:</b><br/>"
        "Given: T_L = -5 + 273 = 268 K, T_H = 30 + 273 = 303 K, W = 1 kW<br/><br/>"
        "(a) COP_Ref = T_L/(T_H - T_L) = 268/(303 - 268) = 268/35 = <b>7.66</b><br/><br/>"
        "(b) Q_L = COP × W = 7.66 × 1 = <b>7.66 kW</b> (refrigerating capacity)<br/><br/>"
        "(c) Q_H = Q_L + W = 7.66 + 1 = <b>8.66 kW</b>",
        styles['Example']))
    
    # Example 3
    content.append(Paragraph("SOLVED EXAMPLE 3: Entropy Change", styles['ExampleTitle']))
    content.append(Paragraph(
        "<b>Problem:</b> 2 kg of water at 80°C is mixed with 3 kg of water at 20°C in an insulated container. "
        "Find the entropy change of the universe. (Cp of water = 4.187 kJ/kgK)",
        styles['Example']))
    content.append(Paragraph(
        "<b>Solution:</b><br/>"
        "Final temperature by energy balance:<br/>"
        "m₁Cp(T₁ - Tf) = m₂Cp(Tf - T₂)<br/>"
        "2(80 - Tf) = 3(Tf - 20)<br/>"
        "160 - 2Tf = 3Tf - 60<br/>"
        "5Tf = 220 → Tf = 44°C = 317 K<br/><br/>"
        "T₁ = 353 K, T₂ = 293 K<br/>"
        "ΔS_hot = m₁Cp ln(Tf/T₁) = 2 × 4.187 × ln(317/353) = 2 × 4.187 × (-0.1075) = -0.900 kJ/K<br/>"
        "ΔS_cold = m₂Cp ln(Tf/T₂) = 3 × 4.187 × ln(317/293) = 3 × 4.187 × (0.0786) = 0.987 kJ/K<br/><br/>"
        "ΔS_universe = -0.900 + 0.987 = <b>+0.087 kJ/K</b><br/>"
        "Positive value confirms this is an irreversible process. ✓",
        styles['Example']))
    
    # Questions
    content.append(Paragraph("POSSIBLE EXAM QUESTIONS - Unit II", styles['QuestionTitle']))
    questions = [
        "1. State the Kelvin-Planck and Clausius statements of the Second Law. Prove their equivalence.",
        "2. What is a reversible process? List the conditions for reversibility.",
        "3. Explain the various causes of irreversibility with examples.",
        "4. Describe the Carnot cycle with P-V and T-S diagrams. Derive the expression for Carnot efficiency.",
        "5. State and prove the Carnot theorem.",
        "6. Explain the reversed Carnot cycle. Derive COP for refrigerator and heat pump.",
        "7. Define entropy. Show that entropy is a property (state function).",
        "8. Derive the Clausius inequality and explain its significance.",
        "9. State and prove the principle of increase of entropy.",
        "10. A heat engine operates between 1000 K and 400 K. It receives 500 kJ/s. Find maximum possible power and heat rejection rate.",
        "11. Two Carnot engines work in series. Source: 1000 K, Sink: 300 K. Equal work output. Find intermediate temperature.",
        "12. 5 kg of water at 90°C is mixed with 5 kg at 10°C. Find entropy change of universe.",
    ]
    for q in questions:
        content.append(Paragraph(q, styles['Question']))
    
    return content


# ==================== UNIT III CONTENT ====================
def build_unit3(styles):
    content = []
    
    content.append(PageBreak())
    content.append(Paragraph("UNIT III: Conduction", styles['UnitTitle']))
    content.append(Spacer(1, 12))
    
    # 3.1 Introduction to Heat Transfer
    content.append(Paragraph("3.1 Introduction to Heat Transfer", styles['TopicTitle']))
    content.append(Paragraph(
        "Heat transfer is the science that deals with the rates of energy transfer between bodies due to "
        "temperature difference. There are three modes of heat transfer:",
        styles['BodyText2']))
    
    data = [
        ['Mode', 'Mechanism', 'Medium Required', 'Rate Law'],
        ['Conduction', 'Molecular vibration/\nelectron transport', 'Solid (mainly)', "Fourier's Law"],
        ['Convection', 'Bulk fluid motion +\nconduction', 'Fluid (liquid/gas)', "Newton's Law of Cooling"],
        ['Radiation', 'Electromagnetic\nwaves', 'No medium needed', "Stefan-Boltzmann Law"],
    ]
    t = Table(data, colWidths=[2.5*cm, 3.5*cm, 3.5*cm, 4.5*cm])
    t.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), HexColor('#e65100')),
        ('TEXTCOLOR', (0, 0), (-1, 0), white),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, -1), 10),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('GRID', (0, 0), (-1, -1), 1, black),
        ('BACKGROUND', (0, 1), (-1, -1), HexColor('#fff3e0')),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('TOPPADDING', (0, 0), (-1, -1), 6),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
    ]))
    content.append(t)
    content.append(Spacer(1, 12))
    
    # 3.2 Fourier's Law
    content.append(Paragraph("3.2 Fourier's Law of Heat Conduction", styles['TopicTitle']))
    content.append(Paragraph(
        "The rate of heat conduction through a material is proportional to the temperature gradient "
        "and the area perpendicular to heat flow.",
        styles['BodyText2']))
    content.append(Paragraph(
        "Q = -kA (dT/dx)", styles['Formula']))
    content.append(Paragraph(
        "Where:<br/>"
        "• Q = Rate of heat transfer (W or J/s)<br/>"
        "• k = Thermal conductivity (W/mK) - a material property<br/>"
        "• A = Cross-sectional area perpendicular to heat flow (m²)<br/>"
        "• dT/dx = Temperature gradient (K/m or °C/m)<br/>"
        "• Negative sign indicates heat flows from high to low temperature",
        styles['BodyText2']))
    
    content.append(Paragraph(
        "NOTE: Thermal conductivity values:<br/>"
        "• Metals: 50-400 W/mK (Copper: 385, Aluminum: 205, Steel: 50)<br/>"
        "• Non-metals: 0.1-5 W/mK (Brick: 0.7, Glass: 1.0)<br/>"
        "• Liquids: 0.1-0.7 W/mK (Water: 0.6)<br/>"
        "• Gases: 0.01-0.1 W/mK (Air: 0.026)",
        styles['Note']))
    
    # 3.3 General Heat Conduction Equation
    content.append(Paragraph("3.3 General Heat Conduction Equation", styles['TopicTitle']))
    
    content.append(Paragraph("<b>Cartesian Coordinates (x, y, z):</b>", styles['SubTopic']))
    content.append(Paragraph(
        "d²T/dx² + d²T/dy² + d²T/dz² + q_gen/k = (1/α)(dT/dt)", styles['Formula']))
    
    content.append(Paragraph("<b>Cylindrical Coordinates (r, φ, z):</b>", styles['SubTopic']))
    content.append(Paragraph(
        "(1/r)d/dr(r dT/dr) + (1/r²)(d²T/dφ²) + d²T/dz² + q_gen/k = (1/α)(dT/dt)", styles['Formula']))
    
    content.append(Paragraph("<b>Spherical Coordinates (r, θ, φ):</b>", styles['SubTopic']))
    content.append(Paragraph(
        "(1/r²)d/dr(r² dT/dr) + (1/r²sinθ)d/dθ(sinθ dT/dθ) + (1/r²sin²θ)(d²T/dφ²) + q_gen/k = (1/α)(dT/dt)", styles['Formula']))
    
    content.append(Paragraph(
        "Where:<br/>"
        "• q_gen = Internal heat generation per unit volume (W/m³)<br/>"
        "• α = Thermal diffusivity = k/(ρ×Cp) (m²/s)<br/>"
        "• ρ = Density (kg/m³), Cp = Specific heat (J/kgK)",
        styles['BodyText2']))
    
    content.append(Paragraph("<b>Special Cases:</b>", styles['SubTopic']))
    content.append(Paragraph(
        "• Steady state (dT/dt = 0): Poisson's equation → ∇²T + q_gen/k = 0<br/>"
        "• No heat generation: Diffusion equation → ∇²T = (1/α)(dT/dt)<br/>"
        "• Steady + No generation: Laplace equation → ∇²T = 0",
        styles['BodyText2']))
    
    return content


def build_unit3_plane_wall(styles):
    content = []
    
    # 3.4 One-Dimensional Steady State Conduction
    content.append(Paragraph("3.4 One-Dimensional Steady State Conduction", styles['TopicTitle']))
    
    content.append(Paragraph("<b>A) Plane Wall (Slab):</b>", styles['SubTopic']))
    content.append(Paragraph(
        "For a plane wall of thickness L, with temperatures T₁ and T₂ on opposite faces:",
        styles['BodyText2']))
    content.append(Paragraph(
        "Q = kA(T₁ - T₂) / L", styles['Formula']))
    content.append(Paragraph(
        "Thermal Resistance (Conduction): R_cond = L / (kA)", styles['Formula']))
    content.append(Paragraph(
        "Thermal Resistance (Convection): R_conv = 1 / (hA)", styles['Formula']))
    
    content.append(Paragraph("<b>Composite Plane Wall:</b>", styles['SubTopic']))
    content.append(Paragraph(
        "For walls in series (layers one after another):", styles['BodyText2']))
    content.append(Paragraph(
        "Q = (T_hot - T_cold) / ΣR_total", styles['Formula']))
    content.append(Paragraph(
        "R_total = (1/h₁A) + (L₁/k₁A) + (L₂/k₂A) + (L₃/k₃A) + (1/h₂A)", styles['Formula']))
    content.append(Paragraph(
        "Where h₁, h₂ = convective heat transfer coefficients on inner and outer surfaces.",
        styles['BodyText2']))
    
    try:
        content.append(Image('/projects/sandbox/diagrams/composite_wall.png', width=14*cm, height=9*cm))
    except:
        pass
    content.append(Spacer(1, 10))
    
    content.append(Paragraph(
        "NOTE: The electrical analogy is very useful:<br/>"
        "• Heat flow (Q) → Current (I)<br/>"
        "• Temperature difference (ΔT) → Voltage (V)<br/>"
        "• Thermal resistance (R) → Electrical resistance (R)<br/>"
        "• Ohm's Law: V = IR → ΔT = QR",
        styles['Note']))
    
    # Cylinder
    content.append(Paragraph("<b>B) Hollow Cylinder:</b>", styles['SubTopic']))
    content.append(Paragraph(
        "For a cylinder of inner radius r₁, outer radius r₂, length L:",
        styles['BodyText2']))
    content.append(Paragraph(
        "Q = 2πkL(T₁ - T₂) / ln(r₂/r₁)", styles['Formula']))
    content.append(Paragraph(
        "R_cond (cylinder) = ln(r₂/r₁) / (2πkL)", styles['Formula']))
    
    content.append(Paragraph("<b>Composite Cylinder:</b>", styles['SubTopic']))
    content.append(Paragraph(
        "Q = (T_i - T_o) / [(1/2πr₁Lh_i) + ln(r₂/r₁)/(2πk₁L) + ln(r₃/r₂)/(2πk₂L) + (1/2πr₃Lh_o)]",
        styles['Formula']))
    
    try:
        content.append(Image('/projects/sandbox/diagrams/cylinder_conduction.png', width=10*cm, height=10*cm))
    except:
        pass
    
    # Sphere
    content.append(Paragraph("<b>C) Hollow Sphere:</b>", styles['SubTopic']))
    content.append(Paragraph(
        "For a sphere of inner radius r₁, outer radius r₂:",
        styles['BodyText2']))
    content.append(Paragraph(
        "Q = 4πk(T₁ - T₂) / (1/r₁ - 1/r₂)", styles['Formula']))
    content.append(Paragraph(
        "R_cond (sphere) = (1/r₁ - 1/r₂) / (4πk) = (r₂-r₁) / (4πk r₁r₂)", styles['Formula']))
    
    content.append(Paragraph("<b>Composite Sphere:</b>", styles['SubTopic']))
    content.append(Paragraph(
        "Q = (T_i - T_o) / [(1/4πr₁²h_i) + (r₂-r₁)/(4πk₁r₁r₂) + (r₃-r₂)/(4πk₂r₂r₃) + (1/4πr₃²h_o)]",
        styles['Formula']))
    
    return content


def build_unit3_heat_gen_fins(styles):
    content = []
    
    # 3.5 Conduction with Internal Heat Generation
    content.append(Paragraph("3.5 Conduction with Internal Heat Generation", styles['TopicTitle']))
    content.append(Paragraph(
        "Heat generation occurs in nuclear fuel rods, electric wires, exothermic chemical reactions, etc.",
        styles['BodyText2']))
    
    content.append(Paragraph("<b>Plane Wall with Uniform Heat Generation:</b>", styles['SubTopic']))
    content.append(Paragraph(
        "Both surfaces at same temperature T_s, wall thickness 2L:", styles['BodyText2']))
    content.append(Paragraph(
        "T(x) = T_s + (q_gen/2k)(L² - x²)", styles['Formula']))
    content.append(Paragraph(
        "T_max (at center, x=0) = T_s + q_gen × L² / (2k)", styles['Formula']))
    
    content.append(Paragraph("<b>Solid Cylinder with Uniform Heat Generation:</b>", styles['SubTopic']))
    content.append(Paragraph(
        "T(r) = T_s + (q_gen/4k)(R² - r²)", styles['Formula']))
    content.append(Paragraph(
        "T_max (at center, r=0) = T_s + q_gen × R² / (4k)", styles['Formula']))
    
    content.append(Paragraph("<b>Solid Sphere with Uniform Heat Generation:</b>", styles['SubTopic']))
    content.append(Paragraph(
        "T(r) = T_s + (q_gen/6k)(R² - r²)", styles['Formula']))
    content.append(Paragraph(
        "T_max (at center, r=0) = T_s + q_gen × R² / (6k)", styles['Formula']))
    
    # 3.6 Extended Surfaces (Fins)
    content.append(Paragraph("3.6 Extended Surfaces (Fins) - Description", styles['TopicTitle']))
    content.append(Paragraph(
        "Fins are extended surfaces used to increase the rate of heat transfer from a surface by increasing "
        "the effective area. Common examples: cooling fins on engines, radiator fins, heat sinks in electronics.",
        styles['BodyText2']))
    
    try:
        content.append(Image('/projects/sandbox/diagrams/fin.png', width=13*cm, height=7.5*cm))
    except:
        pass
    content.append(Spacer(1, 8))
    
    content.append(Paragraph("<b>Key Parameters:</b>", styles['SubTopic']))
    content.append(Paragraph(
        "• P = Perimeter of fin cross-section (m)<br/>"
        "• A_c = Cross-sectional area of fin (m²)<br/>"
        "• k = Thermal conductivity of fin material (W/mK)<br/>"
        "• h = Convective heat transfer coefficient (W/m²K)<br/>"
        "• L = Length of fin (m)<br/>"
        "• m = √(hP / kA_c) - fin parameter (1/m)",
        styles['BodyText2']))
    
    content.append(Paragraph("<b>Governing Equation:</b>", styles['SubTopic']))
    content.append(Paragraph(
        "d²θ/dx² - m²θ = 0,  where θ = T - T∞ (excess temperature)", styles['Formula']))
    
    content.append(Paragraph("<b>Fin Types and Heat Transfer:</b>", styles['SubTopic']))
    data = [
        ['Fin Tip Condition', 'Heat Transfer (Q_fin)'],
        ['Infinitely long fin\n(T→T∞ as x→∞)', 'Q = √(hPkA_c) × (T_b - T∞)'],
        ['Insulated tip\n(dT/dx=0 at x=L)', 'Q = √(hPkA_c) × (T_b-T∞) × tanh(mL)'],
        ['Finite length with\nconvection at tip', 'Q = √(hPkA_c)×(T_b-T∞)×\ntanh(mL + h/mk)/(1+h/mk×tanh(mL))'],
    ]
    t = Table(data, colWidths=[5*cm, 9.5*cm])
    t.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), HexColor('#2e7d32')),
        ('TEXTCOLOR', (0, 0), (-1, 0), white),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, -1), 9),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('GRID', (0, 0), (-1, -1), 1, black),
        ('BACKGROUND', (0, 1), (-1, -1), HexColor('#e8f5e9')),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('TOPPADDING', (0, 0), (-1, -1), 8),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 8),
    ]))
    content.append(t)
    content.append(Spacer(1, 10))
    
    content.append(Paragraph("<b>Fin Efficiency and Effectiveness:</b>", styles['SubTopic']))
    content.append(Paragraph(
        "η_fin = Q_fin / Q_max = Q_fin / [hA_fin(T_b - T∞)]", styles['Formula']))
    content.append(Paragraph(
        "ε_fin = Q_with_fin / Q_without_fin = Q_fin / [hA_c(T_b - T∞)]", styles['Formula']))
    content.append(Paragraph(
        "For insulated tip: η_fin = tanh(mL) / (mL)", styles['Formula']))
    content.append(Paragraph(
        "NOTE: Fins are effective when:<br/>"
        "• Fin material has high thermal conductivity (k)<br/>"
        "• Convective coefficient (h) is low (i.e., in gases, not liquids)<br/>"
        "• ε_fin > 2 is generally considered worthwhile",
        styles['Note']))
    
    return content


def build_unit3_examples(styles):
    content = []
    
    # Example 1
    content.append(Paragraph("SOLVED EXAMPLE 1: Composite Wall", styles['ExampleTitle']))
    content.append(Paragraph(
        "<b>Problem:</b> A furnace wall consists of 3 layers:<br/>"
        "Layer 1: Fire brick, k₁ = 1.0 W/mK, L₁ = 25 cm<br/>"
        "Layer 2: Insulation, k₂ = 0.05 W/mK, L₂ = 5 cm<br/>"
        "Layer 3: Steel, k₃ = 50 W/mK, L₃ = 1 cm<br/>"
        "Inner surface: 900°C, Outer surface: 40°C. Area = 1 m²<br/>"
        "Find: (a) Heat flow rate (b) Interface temperatures.",
        styles['Example']))
    content.append(Paragraph(
        "<b>Solution:</b><br/>"
        "R₁ = L₁/(k₁A) = 0.25/(1.0×1) = 0.25 K/W<br/>"
        "R₂ = L₂/(k₂A) = 0.05/(0.05×1) = 1.0 K/W<br/>"
        "R₃ = L₃/(k₃A) = 0.01/(50×1) = 0.0002 K/W<br/>"
        "R_total = 0.25 + 1.0 + 0.0002 = 1.2502 K/W<br/><br/>"
        "(a) Q = ΔT/R_total = (900-40)/1.2502 = <b>688 W</b><br/><br/>"
        "(b) T₂ = T₁ - Q×R₁ = 900 - 688×0.25 = <b>728°C</b> (between brick and insulation)<br/>"
        "T₃ = T₂ - Q×R₂ = 728 - 688×1.0 = <b>40°C</b> (between insulation and steel)<br/>"
        "Note: Almost all temperature drop occurs across the insulation (highest resistance).",
        styles['Example']))
    
    # Example 2
    content.append(Paragraph("SOLVED EXAMPLE 2: Hollow Cylinder", styles['ExampleTitle']))
    content.append(Paragraph(
        "<b>Problem:</b> A steam pipe (k = 50 W/mK) has inner radius 5 cm and outer radius 6 cm. "
        "It is covered with 3 cm thick insulation (k = 0.1 W/mK). "
        "Inner surface temperature = 300°C, outer insulation surface = 50°C. "
        "Find heat loss per meter length.",
        styles['Example']))
    content.append(Paragraph(
        "<b>Solution:</b><br/>"
        "r₁ = 0.05 m, r₂ = 0.06 m, r₃ = 0.09 m, L = 1 m<br/>"
        "R_pipe = ln(r₂/r₁)/(2πk₁L) = ln(0.06/0.05)/(2π×50×1) = 0.1823/(314.16) = 0.00058 K/W<br/>"
        "R_insulation = ln(r₃/r₂)/(2πk₂L) = ln(0.09/0.06)/(2π×0.1×1) = 0.4055/(0.6283) = 0.6453 K/W<br/>"
        "R_total = 0.00058 + 0.6453 = 0.6459 K/W<br/><br/>"
        "Q = (300-50)/0.6459 = <b>387.1 W/m</b><br/>"
        "Note: Pipe resistance is negligible compared to insulation.",
        styles['Example']))
    
    # Example 3
    content.append(Paragraph("SOLVED EXAMPLE 3: Heat Generation in Cylinder", styles['ExampleTitle']))
    content.append(Paragraph(
        "<b>Problem:</b> An electric wire of 2 mm diameter and 0.5 m length has k = 20 W/mK. "
        "It generates heat at 5 × 10⁸ W/m³. Surface temperature is 150°C. "
        "Find the center temperature.",
        styles['Example']))
    content.append(Paragraph(
        "<b>Solution:</b><br/>"
        "R = 0.001 m (radius = diameter/2), q_gen = 5×10⁸ W/m³<br/>"
        "T_max = T_s + q_gen × R²/(4k)<br/>"
        "T_max = 150 + (5×10⁸ × 0.001²)/(4×20)<br/>"
        "T_max = 150 + (5×10⁸ × 10⁻⁶)/80<br/>"
        "T_max = 150 + 500/80<br/>"
        "T_max = 150 + 6.25 = <b>156.25°C</b>",
        styles['Example']))
    
    # Questions
    content.append(Paragraph("POSSIBLE EXAM QUESTIONS - Unit III", styles['QuestionTitle']))
    questions = [
        "1. State Fourier's Law of heat conduction. Explain the significance of thermal conductivity.",
        "2. Derive the general heat conduction equation in Cartesian coordinates.",
        "3. Derive the general heat conduction equation in cylindrical coordinates.",
        "4. Derive the expression for temperature distribution and heat flow through a composite plane wall.",
        "5. Derive the expression for heat flow through a hollow cylinder and composite cylinder.",
        "6. Derive the expression for heat flow through a hollow sphere.",
        "7. Explain the thermal resistance concept and electrical analogy.",
        "8. Derive the temperature distribution in a plane wall with uniform heat generation.",
        "9. A composite wall has 3 layers with given k, L values. Inner temp = 800°C, outer temp = 50°C. Find Q and interface temperatures.",
        "10. Derive the governing differential equation for a fin. Solve for infinitely long fin case.",
        "11. Define fin efficiency and fin effectiveness. When are fins most effective?",
        "12. A rod (k=100 W/mK, d=2cm, L=10cm) is attached to a wall at 200°C. Surrounding: 30°C, h=20 W/m²K. Find heat loss (insulated tip).",
        "13. Derive the expression for critical radius of insulation for a cylinder. Explain its significance.",
    ]
    for q in questions:
        content.append(Paragraph(q, styles['Question']))
    
    return content


# ==================== UNIT IV CONTENT ====================
def build_unit4(styles):
    content = []
    
    content.append(PageBreak())
    content.append(Paragraph("UNIT IV: Convection", styles['UnitTitle']))
    content.append(Spacer(1, 12))
    
    # 4.1 Introduction
    content.append(Paragraph("4.1 Introduction to Convection", styles['TopicTitle']))
    content.append(Paragraph(
        "Convection is the mode of heat transfer between a solid surface and adjacent fluid in motion. "
        "It involves both conduction (at the surface) and bulk fluid motion (away from the surface).",
        styles['BodyText2']))
    content.append(Paragraph(
        "Newton's Law of Cooling:  Q = hA(T_s - T∞)", styles['Formula']))
    content.append(Paragraph(
        "Where:<br/>"
        "• h = Convective heat transfer coefficient (W/m²K)<br/>"
        "• A = Surface area (m²)<br/>"
        "• T_s = Surface temperature (K or °C)<br/>"
        "• T∞ = Free stream fluid temperature (K or °C)",
        styles['BodyText2']))
    
    content.append(Paragraph("<b>Types of Convection:</b>", styles['SubTopic']))
    data = [
        ['Type', 'Driving Force', 'Examples', 'Typical h (W/m²K)'],
        ['Forced Convection', 'External force\n(pump, fan, wind)', 'Car radiator, AC duct,\nwind on building', '25 - 250 (gas)\n50 - 20000 (liquid)'],
        ['Natural (Free)\nConvection', 'Buoyancy force\n(density difference)', 'Hot plate in still air,\nradiator heating room', '5 - 25 (gas)\n20 - 1000 (liquid)'],
    ]
    t = Table(data, colWidths=[3*cm, 3*cm, 4*cm, 4.5*cm])
    t.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), HexColor('#0d47a1')),
        ('TEXTCOLOR', (0, 0), (-1, 0), white),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, -1), 9),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('GRID', (0, 0), (-1, -1), 1, black),
        ('BACKGROUND', (0, 1), (-1, -1), HexColor('#e3f2fd')),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('TOPPADDING', (0, 0), (-1, -1), 6),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
    ]))
    content.append(t)
    content.append(Spacer(1, 12))
    
    # 4.2 Boundary Layer Theory
    content.append(Paragraph("4.2 Boundary Layer Theory", styles['TopicTitle']))
    content.append(Paragraph(
        "When fluid flows over a surface, the fluid particles in contact with the surface have zero velocity "
        "(no-slip condition). A thin region develops near the surface where velocity varies from zero to the "
        "free-stream velocity. This region is the <b>boundary layer</b>.",
        styles['BodyText2']))
    
    content.append(Paragraph("<b>Hydrodynamic (Velocity) Boundary Layer:</b>", styles['SubTopic']))
    content.append(Paragraph(
        "• The region where velocity varies from 0 (at wall) to 0.99U∞<br/>"
        "• Thickness δ increases along the plate: δ ∝ √x (laminar)<br/>"
        "• Transition from laminar to turbulent occurs at Re_x ≈ 5 × 10⁵",
        styles['BodyText2']))
    
    content.append(Paragraph("<b>Thermal Boundary Layer:</b>", styles['SubTopic']))
    content.append(Paragraph(
        "• The region where temperature varies from T_s (at wall) to 0.99T∞<br/>"
        "• Thermal boundary layer thickness: δ_t<br/>"
        "• Relationship: δ/δ_t = Pr^(1/3) (for Pr ≥ 0.6)",
        styles['BodyText2']))
    
    try:
        content.append(Image('/projects/sandbox/diagrams/boundary_layer.png', width=14*cm, height=9*cm))
    except:
        pass
    
    return content


def build_unit4_dimensionless(styles):
    content = []
    
    # 4.3 Dimensional Analysis - Important Dimensionless Numbers
    content.append(Paragraph("4.3 Dimensional Analysis - Key Dimensionless Numbers", styles['TopicTitle']))
    
    data = [
        ['Number', 'Formula', 'Physical Meaning', 'Significance'],
        ['Reynolds (Re)', 'Re = ρVL/μ = VL/ν', 'Inertia force /\nViscous force', 'Determines laminar\nor turbulent flow'],
        ['Prandtl (Pr)', 'Pr = μCp/k = ν/α', 'Momentum diffusivity /\nThermal diffusivity', 'Relates velocity &\nthermal B.L.'],
        ['Nusselt (Nu)', 'Nu = hL/k_f', 'Convection /\nConduction', 'Dimensionless h\n(what we solve for)'],
        ['Grashof (Gr)', 'Gr = gβΔTL³/ν²', 'Buoyancy force /\nViscous force', 'Role of Re in\nnatural convection'],
        ['Rayleigh (Ra)', 'Ra = Gr × Pr', 'Buoyancy × thermal\neffects', 'Determines natural\nconv. regime'],
        ['Stanton (St)', 'St = Nu/(Re×Pr)\n= h/(ρVCp)', 'Heat transferred /\nThermal capacity', 'Used in pipe flow\ncorrelations'],
    ]
    t = Table(data, colWidths=[2.5*cm, 3.5*cm, 3.5*cm, 3.5*cm])
    t.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), HexColor('#1b5e20')),
        ('TEXTCOLOR', (0, 0), (-1, 0), white),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, -1), 9),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('GRID', (0, 0), (-1, -1), 1, black),
        ('BACKGROUND', (0, 1), (-1, -1), HexColor('#e8f5e9')),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('TOPPADDING', (0, 0), (-1, -1), 6),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 8),
    ]))
    content.append(t)
    content.append(Spacer(1, 12))
    
    content.append(Paragraph(
        "NOTE: Key values to remember:<br/>"
        "• ν = kinematic viscosity = μ/ρ (m²/s)<br/>"
        "• α = thermal diffusivity = k/(ρCp) (m²/s)<br/>"
        "• β = volumetric expansion coefficient = 1/T (for ideal gas, T in K)<br/>"
        "• k_f = thermal conductivity of FLUID (not solid)",
        styles['Note']))
    
    # 4.4 Flow Over Flat Plate
    content.append(Paragraph("4.4 Forced Convection - Flow Over a Flat Plate", styles['TopicTitle']))
    
    content.append(Paragraph("<b>Laminar Flow (Re_x < 5×10⁵):</b>", styles['SubTopic']))
    content.append(Paragraph(
        "Local: Nu_x = 0.332 × Re_x^(1/2) × Pr^(1/3)", styles['Formula']))
    content.append(Paragraph(
        "Average: Nu_L = 0.664 × Re_L^(1/2) × Pr^(1/3)", styles['Formula']))
    content.append(Paragraph(
        "Boundary layer thickness: δ = 5x / √(Re_x)", styles['BodyText2']))
    
    content.append(Paragraph("<b>Turbulent Flow (Re_x > 5×10⁵):</b>", styles['SubTopic']))
    content.append(Paragraph(
        "Local: Nu_x = 0.0296 × Re_x^(4/5) × Pr^(1/3)", styles['Formula']))
    content.append(Paragraph(
        "Average (mixed laminar+turbulent): Nu_L = (0.037 Re_L^(4/5) - 871) × Pr^(1/3)", styles['Formula']))
    
    # 4.5 Flow Over Cylinders and Spheres
    content.append(Paragraph("4.5 Forced Convection - Flow Over Cylinders and Spheres", styles['TopicTitle']))
    
    content.append(Paragraph("<b>Cylinder (Churchill-Bernstein correlation):</b>", styles['SubTopic']))
    content.append(Paragraph(
        "Nu_D = 0.3 + [0.62 Re_D^(1/2) Pr^(1/3)] / [1+(0.4/Pr)^(2/3)]^(1/4) × [1+(Re_D/282000)^(5/8)]^(4/5)",
        styles['Formula']))
    content.append(Paragraph(
        "Valid for Re×Pr > 0.2. Properties at film temperature T_f = (T_s + T∞)/2",
        styles['BodyText2']))
    
    content.append(Paragraph("<b>Sphere:</b>", styles['SubTopic']))
    content.append(Paragraph(
        "Nu_D = 2 + 0.6 Re_D^(1/2) × Pr^(1/3)  (for 1 < Re < 70000)", styles['Formula']))
    
    # 4.6 Tube Bank
    content.append(Paragraph("4.6 Forced Convection - Tube Bank", styles['TopicTitle']))
    content.append(Paragraph(
        "For flow across a bank of tubes (as in heat exchangers), the Nusselt number depends on "
        "the arrangement (inline or staggered) and the number of rows.",
        styles['BodyText2']))
    content.append(Paragraph(
        "Nu_D = C × Re_D,max^m × Pr^(1/3) × (Pr/Pr_s)^(1/4)", styles['Formula']))
    content.append(Paragraph(
        "Where C and m are constants from tables depending on arrangement and Re_D,max.<br/>"
        "Re_D,max uses maximum velocity: V_max = V∞ × S_T/(S_T - D) for inline arrangement.",
        styles['BodyText2']))
    
    return content


def build_unit4_internal_natural(styles):
    content = []
    
    # 4.7 Internal Flow - Pipes
    content.append(Paragraph("4.7 Forced Convection - Internal Flow Through Pipes", styles['TopicTitle']))
    content.append(Paragraph(
        "For flow inside pipes, the critical Reynolds number for transition is Re_D = 2300.",
        styles['BodyText2']))
    content.append(Paragraph(
        "Re_D = ρVD/μ = VD/ν  (D = diameter for circular pipe)", styles['Formula']))
    
    content.append(Paragraph("<b>Laminar Flow (Re < 2300):</b>", styles['SubTopic']))
    content.append(Paragraph(
        "• Constant wall temperature: Nu_D = 3.66<br/>"
        "• Constant wall heat flux: Nu_D = 4.36<br/>"
        "• Entry region (Sieder-Tate): Nu_D = 1.86(Re×Pr×D/L)^(1/3) × (μ/μ_w)^(0.14)",
        styles['BodyText2']))
    
    content.append(Paragraph("<b>Turbulent Flow (Re > 10000):</b>", styles['SubTopic']))
    content.append(Paragraph(
        "Dittus-Boelter equation: Nu_D = 0.023 × Re_D^(0.8) × Pr^n", styles['Formula']))
    content.append(Paragraph(
        "Where n = 0.4 (heating of fluid) or n = 0.3 (cooling of fluid)<br/>"
        "Valid for: 0.6 ≤ Pr ≤ 160, Re > 10000, L/D > 10",
        styles['BodyText2']))
    
    content.append(Paragraph("<b>For non-circular cross-sections:</b>", styles['SubTopic']))
    content.append(Paragraph(
        "Use hydraulic diameter: D_h = 4A_c / P  (A_c = cross-section area, P = wetted perimeter)",
        styles['Formula']))
    
    # 4.8 Natural Convection
    content.append(Paragraph("4.8 Natural (Free) Convection", styles['TopicTitle']))
    content.append(Paragraph(
        "In natural convection, fluid motion is caused by buoyancy forces arising from density differences "
        "due to temperature variations. No external mechanical device drives the flow.",
        styles['BodyText2']))
    
    try:
        content.append(Image('/projects/sandbox/diagrams/natural_convection.png', width=10*cm, height=8.5*cm))
    except:
        pass
    content.append(Spacer(1, 8))
    
    content.append(Paragraph("<b>General correlation for natural convection:</b>", styles['SubTopic']))
    content.append(Paragraph(
        "Nu = C × (Gr × Pr)^n = C × Ra^n", styles['Formula']))
    
    content.append(Paragraph("<b>Vertical Plate:</b>", styles['SubTopic']))
    data = [
        ['Range of Ra_L', 'C', 'n', 'Flow Regime'],
        ['10⁴ to 10⁹', '0.59', '1/4', 'Laminar'],
        ['10⁹ to 10¹³', '0.10', '1/3', 'Turbulent'],
    ]
    t = Table(data, colWidths=[3.5*cm, 2*cm, 2*cm, 3*cm])
    t.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), HexColor('#e65100')),
        ('TEXTCOLOR', (0, 0), (-1, 0), white),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, -1), 10),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('GRID', (0, 0), (-1, -1), 1, black),
        ('BACKGROUND', (0, 1), (-1, -1), HexColor('#fff3e0')),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('TOPPADDING', (0, 0), (-1, -1), 6),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
    ]))
    content.append(t)
    content.append(Spacer(1, 8))
    
    content.append(Paragraph("<b>Horizontal Plate:</b>", styles['SubTopic']))
    content.append(Paragraph(
        "• Hot surface facing up (or cold surface facing down):<br/>"
        "  Nu = 0.54 Ra^(1/4) for 10⁴ < Ra < 10⁷<br/>"
        "  Nu = 0.15 Ra^(1/3) for 10⁷ < Ra < 10¹¹<br/>"
        "• Hot surface facing down (or cold surface facing up):<br/>"
        "  Nu = 0.27 Ra^(1/4) for 10⁵ < Ra < 10¹¹",
        styles['BodyText2']))
    
    content.append(Paragraph("<b>Inclined Plate:</b>", styles['SubTopic']))
    content.append(Paragraph(
        "For inclined plates at angle θ from vertical, replace g with g×cos(θ) in Grashof number:<br/>"
        "Gr_θ = g×cos(θ)×β×ΔT×L³/ν² (valid for θ < 60° from vertical)",
        styles['BodyText2']))
    
    content.append(Paragraph(
        "NOTE: In natural convection, properties are evaluated at film temperature:<br/>"
        "T_f = (T_s + T∞)/2<br/>"
        "Characteristic length: L = height (vertical plate), L = A_s/P (horizontal plate)",
        styles['Note']))
    
    return content


def build_unit4_examples(styles):
    content = []
    
    # Example 1
    content.append(Paragraph("SOLVED EXAMPLE 1: Forced Convection - Flat Plate", styles['ExampleTitle']))
    content.append(Paragraph(
        "<b>Problem:</b> Air at 20°C flows over a flat plate at 60°C with velocity 3 m/s. "
        "Plate length = 0.5 m. Find the average heat transfer coefficient.<br/>"
        "Properties of air at T_f = 40°C: ν = 16.96×10⁻⁶ m²/s, k = 0.0271 W/mK, Pr = 0.711",
        styles['Example']))
    content.append(Paragraph(
        "<b>Solution:</b><br/>"
        "Step 1: Find Reynolds number<br/>"
        "Re_L = VL/ν = (3 × 0.5)/(16.96×10⁻⁶) = 88,443<br/>"
        "Since Re_L < 5×10⁵ → Laminar flow<br/><br/>"
        "Step 2: Find Nusselt number<br/>"
        "Nu_L = 0.664 × Re_L^(1/2) × Pr^(1/3)<br/>"
        "Nu_L = 0.664 × (88443)^(0.5) × (0.711)^(1/3)<br/>"
        "Nu_L = 0.664 × 297.4 × 0.893<br/>"
        "Nu_L = 176.4<br/><br/>"
        "Step 3: Find h<br/>"
        "h = Nu_L × k / L = 176.4 × 0.0271 / 0.5<br/>"
        "h = <b>9.56 W/m²K</b>",
        styles['Example']))
    
    # Example 2
    content.append(Paragraph("SOLVED EXAMPLE 2: Internal Flow - Pipe (Turbulent)", styles['ExampleTitle']))
    content.append(Paragraph(
        "<b>Problem:</b> Water at 60°C flows through a 2.5 cm diameter pipe at 2 m/s. "
        "Pipe wall temperature = 100°C. Find h using Dittus-Boelter equation.<br/>"
        "Properties of water at 60°C: ρ=983 kg/m³, μ=4.67×10⁻⁴ Pa.s, k=0.654 W/mK, Pr=2.99",
        styles['Example']))
    content.append(Paragraph(
        "<b>Solution:</b><br/>"
        "Step 1: Reynolds number<br/>"
        "Re = ρVD/μ = (983 × 2 × 0.025)/(4.67×10⁻⁴) = 105,139<br/>"
        "Since Re > 10000 → Turbulent flow ✓<br/><br/>"
        "Step 2: Nusselt number (heating: n = 0.4)<br/>"
        "Nu = 0.023 × Re^(0.8) × Pr^(0.4)<br/>"
        "Nu = 0.023 × (105139)^(0.8) × (2.99)^(0.4)<br/>"
        "Nu = 0.023 × 13116 × 1.516<br/>"
        "Nu = 457.3<br/><br/>"
        "Step 3: Heat transfer coefficient<br/>"
        "h = Nu × k / D = 457.3 × 0.654 / 0.025<br/>"
        "h = <b>11,959 W/m²K</b>",
        styles['Example']))
    
    # Example 3
    content.append(Paragraph("SOLVED EXAMPLE 3: Natural Convection - Vertical Plate", styles['ExampleTitle']))
    content.append(Paragraph(
        "<b>Problem:</b> A vertical plate (0.3 m high) is maintained at 80°C in still air at 20°C. "
        "Find the average heat transfer coefficient.<br/>"
        "Properties at T_f=50°C: ν=17.95×10⁻⁶ m²/s, k=0.0283 W/mK, Pr=0.698, β=1/323 K⁻¹",
        styles['Example']))
    content.append(Paragraph(
        "<b>Solution:</b><br/>"
        "Step 1: Grashof number<br/>"
        "Gr = gβΔTL³/ν² = (9.81 × (1/323) × 60 × 0.3³)/(17.95×10⁻⁶)²<br/>"
        "Gr = (9.81 × 0.003096 × 60 × 0.027)/(3.222×10⁻¹⁰)<br/>"
        "Gr = 0.04917 / (3.222×10⁻¹⁰) = 1.526×10⁸<br/><br/>"
        "Step 2: Rayleigh number<br/>"
        "Ra = Gr × Pr = 1.526×10⁸ × 0.698 = 1.065×10⁸<br/>"
        "Since 10⁴ < Ra < 10⁹ → Laminar, use C=0.59, n=1/4<br/><br/>"
        "Step 3: Nusselt number<br/>"
        "Nu = 0.59 × Ra^(1/4) = 0.59 × (1.065×10⁸)^(0.25)<br/>"
        "Nu = 0.59 × 101.6 = 59.9<br/><br/>"
        "Step 4: h = Nu×k/L = 59.9×0.0283/0.3 = <b>5.65 W/m²K</b>",
        styles['Example']))
    
    # Questions
    content.append(Paragraph("POSSIBLE EXAM QUESTIONS - Unit IV", styles['QuestionTitle']))
    questions = [
        "1. Explain boundary layer concept. Distinguish between hydrodynamic and thermal boundary layers.",
        "2. Define and explain the physical significance of Re, Pr, Nu, Gr, Ra numbers.",
        "3. Explain the concept of dimensional analysis in convection. What is Buckingham Pi theorem?",
        "4. Derive the expression for heat transfer for laminar flow over a flat plate.",
        "5. Air at 30°C flows over a 1m flat plate at 100°C with velocity 5 m/s. Find average h and total heat transfer.",
        "6. Explain flow over cylinders. What is the effect of separation?",
        "7. Derive the Dittus-Boelter equation for turbulent flow in pipes. State assumptions and limitations.",
        "8. Water flows at 3 m/s through a 5 cm pipe at 80°C. Wall at 120°C. Find h and heat transfer for 2m length.",
        "9. Explain the mechanism of natural convection. What role does buoyancy play?",
        "10. Derive the governing equations for natural convection on a vertical plate.",
        "11. A vertical plate (0.5m × 0.5m) at 120°C is in still air at 30°C. Find total heat loss by natural convection.",
        "12. Explain natural convection on horizontal and inclined surfaces with correlations.",
        "13. Compare forced and natural convection. Under what conditions is mixed convection important?",
    ]
    for q in questions:
        content.append(Paragraph(q, styles['Question']))
    
    return content


# ==================== UNIT V CONTENT ====================
def build_unit5(styles):
    content = []
    
    content.append(PageBreak())
    content.append(Paragraph("UNIT V: Radiation", styles['UnitTitle']))
    content.append(Spacer(1, 12))
    
    # 5.1 Introduction
    content.append(Paragraph("5.1 Radiation Heat Transfer - Introduction", styles['TopicTitle']))
    content.append(Paragraph(
        "<b>Thermal radiation</b> is electromagnetic energy emitted by a body due to its temperature. "
        "Unlike conduction and convection, radiation does NOT require any medium - it can travel through vacuum. "
        "All bodies above absolute zero (0 K) emit radiation.",
        styles['BodyText2']))
    content.append(Paragraph(
        "• Radiation travels at the speed of light (3×10⁸ m/s)<br/>"
        "• Thermal radiation wavelength range: 0.1 to 100 μm<br/>"
        "• Visible light: 0.4 to 0.76 μm (subset of thermal radiation)<br/>"
        "• Relationship: c = λν (speed = wavelength × frequency)",
        styles['BodyText2']))
    
    # 5.2 Laws of Radiation
    content.append(Paragraph("5.2 Laws of Radiation", styles['TopicTitle']))
    
    content.append(Paragraph("<b>A) Stefan-Boltzmann Law:</b>", styles['SubTopic']))
    content.append(Paragraph(
        "The total emissive power of a black body is proportional to the fourth power of its absolute temperature.",
        styles['BodyText2']))
    content.append(Paragraph(
        "E_b = σ T⁴", styles['Formula']))
    content.append(Paragraph(
        "Where:<br/>"
        "• E_b = Emissive power of black body (W/m²)<br/>"
        "• σ = Stefan-Boltzmann constant = 5.67 × 10⁻⁸ W/m²K⁴<br/>"
        "• T = Absolute temperature (K)",
        styles['BodyText2']))
    
    content.append(Paragraph("<b>B) Planck's Law:</b>", styles['SubTopic']))
    content.append(Paragraph(
        "Gives the spectral distribution of black body radiation:",
        styles['BodyText2']))
    content.append(Paragraph(
        "E_bλ = C₁ / [λ⁵(e^(C₂/λT) - 1)]", styles['Formula']))
    content.append(Paragraph(
        "Where C₁ = 3.742×10⁸ W.μm⁴/m², C₂ = 1.439×10⁴ μm.K",
        styles['BodyText2']))
    
    content.append(Paragraph("<b>C) Wien's Displacement Law:</b>", styles['SubTopic']))
    content.append(Paragraph(
        "The wavelength at which maximum emission occurs is inversely proportional to temperature.",
        styles['BodyText2']))
    content.append(Paragraph(
        "λ_max × T = 2898 μm.K", styles['Formula']))
    content.append(Paragraph(
        "Example: Sun (T≈5800K) → λ_max = 2898/5800 = 0.5 μm (visible light - yellow-green)",
        styles['BodyText2']))
    
    content.append(Paragraph("<b>D) Kirchhoff's Law:</b>", styles['SubTopic']))
    content.append(Paragraph(
        "At thermal equilibrium, the emissivity of a body equals its absorptivity at the same "
        "temperature and wavelength.",
        styles['BodyText2']))
    content.append(Paragraph(
        "ε = α  (at thermal equilibrium)", styles['Formula']))
    
    return content


def build_unit5_blackbody(styles):
    content = []
    
    # 5.3 Black Body Concept
    content.append(Paragraph("5.3 Black Body Concept", styles['TopicTitle']))
    content.append(Paragraph(
        "A <b>black body</b> is an ideal body that:<br/>"
        "• Absorbs ALL incident radiation (absorptivity α = 1)<br/>"
        "• Emits maximum radiation at any given temperature<br/>"
        "• Emits radiation uniformly in all directions (diffuse emitter)<br/>"
        "No real body is a perfect black body, but it serves as a reference standard.",
        styles['BodyText2']))
    
    content.append(Paragraph("<b>Radiation Properties of Real Surfaces:</b>", styles['SubTopic']))
    content.append(Paragraph(
        "For incident radiation on a surface: α + ρ + τ = 1", styles['Formula']))
    content.append(Paragraph(
        "Where:<br/>"
        "• α = Absorptivity (fraction absorbed)<br/>"
        "• ρ = Reflectivity (fraction reflected)<br/>"
        "• τ = Transmissivity (fraction transmitted)<br/>"
        "For opaque bodies (most solids): τ = 0, so α + ρ = 1",
        styles['BodyText2']))
    
    # 5.4 Gray Body Radiation
    content.append(Paragraph("5.4 Gray Body and Emissive Power", styles['TopicTitle']))
    content.append(Paragraph(
        "A <b>gray body</b> has constant emissivity (ε) independent of wavelength. "
        "Most engineering calculations assume gray body behavior.",
        styles['BodyText2']))
    content.append(Paragraph(
        "Emissivity: ε = E / E_b = E / (σT⁴)", styles['Formula']))
    content.append(Paragraph(
        "E = εσT⁴  (Emissive power of a real/gray body)", styles['Formula']))
    
    data = [
        ['Surface', 'Emissivity (ε)', 'Surface', 'Emissivity (ε)'],
        ['Black body', '1.0', 'Polished copper', '0.03'],
        ['White paint', '0.9-0.95', 'Polished aluminum', '0.05'],
        ['Oxidized steel', '0.8', 'Polished silver', '0.02'],
        ['Brick/Concrete', '0.9', 'Water', '0.96'],
        ['Human skin', '0.95', 'Glass', '0.9'],
    ]
    t = Table(data, colWidths=[3.5*cm, 3*cm, 3.5*cm, 3*cm])
    t.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), HexColor('#b71c1c')),
        ('TEXTCOLOR', (0, 0), (-1, 0), white),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, -1), 10),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('GRID', (0, 0), (-1, -1), 1, black),
        ('BACKGROUND', (0, 1), (-1, -1), HexColor('#ffebee')),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('TOPPADDING', (0, 0), (-1, -1), 5),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 5),
    ]))
    content.append(t)
    content.append(Spacer(1, 12))
    
    # 5.5 Radiation Shape Factor
    content.append(Paragraph("5.5 Radiation Shape Factor (View Factor)", styles['TopicTitle']))
    content.append(Paragraph(
        "The <b>shape factor (F₁₂)</b> is the fraction of radiation leaving surface 1 that reaches surface 2. "
        "It depends only on geometry (size, shape, orientation, and distance).",
        styles['BodyText2']))
    content.append(Paragraph(
        "F₁₂ = (Radiation from 1 reaching 2) / (Total radiation from 1)", styles['Formula']))
    
    content.append(Paragraph("<b>Properties of Shape Factor:</b>", styles['SubTopic']))
    content.append(Paragraph(
        "• Reciprocity: A₁F₁₂ = A₂F₂₁<br/>"
        "• Summation rule: ΣF_ij = 1 (for an enclosure, j=1 to N)<br/>"
        "• For convex or flat surface: F_ii = 0 (cannot see itself)<br/>"
        "• For concave surface: F_ii > 0",
        styles['BodyText2']))
    
    content.append(Paragraph("<b>Common Shape Factors:</b>", styles['SubTopic']))
    data2 = [
        ['Configuration', 'Shape Factor'],
        ['Two parallel infinite plates', 'F₁₂ = 1'],
        ['Small body (1) inside large enclosure (2)', 'F₁₂ = 1'],
        ['Two equal parallel discs (far apart)', 'F₁₂ = (D/2S)²'],
        ['Perpendicular surfaces sharing edge', 'Use charts/tables'],
    ]
    t2 = Table(data2, colWidths=[7*cm, 6*cm])
    t2.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), HexColor('#4a148c')),
        ('TEXTCOLOR', (0, 0), (-1, 0), white),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, -1), 10),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('GRID', (0, 0), (-1, -1), 1, black),
        ('BACKGROUND', (0, 1), (-1, -1), HexColor('#f3e5f5')),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('TOPPADDING', (0, 0), (-1, -1), 6),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
    ]))
    content.append(t2)
    content.append(Spacer(1, 10))
    
    return content


def build_unit5_exchange_shields(styles):
    content = []
    
    # 5.6 Radiation Heat Exchange
    content.append(Paragraph("5.6 Radiation Heat Exchange Between Surfaces", styles['TopicTitle']))
    
    content.append(Paragraph("<b>Between Two Black Bodies:</b>", styles['SubTopic']))
    content.append(Paragraph(
        "Q₁₂ = A₁ F₁₂ σ (T₁⁴ - T₂⁴)", styles['Formula']))
    
    content.append(Paragraph("<b>Between Two Gray Bodies (using Radiosity method):</b>", styles['SubTopic']))
    content.append(Paragraph(
        "The net radiation exchange uses the concept of radiosity (J) and resistance network:",
        styles['BodyText2']))
    content.append(Paragraph(
        "Q₁₂ = σ(T₁⁴ - T₂⁴) / [(1-ε₁)/(ε₁A₁) + 1/(A₁F₁₂) + (1-ε₂)/(ε₂A₂)]", styles['Formula']))
    content.append(Paragraph(
        "Where:<br/>"
        "• (1-ε₁)/(ε₁A₁) = Surface resistance of body 1<br/>"
        "• 1/(A₁F₁₂) = Space resistance (geometric)<br/>"
        "• (1-ε₂)/(ε₂A₂) = Surface resistance of body 2",
        styles['BodyText2']))
    
    content.append(Paragraph("<b>Special Case: Two Infinite Parallel Plates:</b>", styles['SubTopic']))
    content.append(Paragraph(
        "A₁ = A₂ = A, F₁₂ = 1", styles['BodyText2']))
    content.append(Paragraph(
        "Q₁₂ = Aσ(T₁⁴-T₂⁴) / (1/ε₁ + 1/ε₂ - 1)", styles['Formula']))
    
    content.append(Paragraph("<b>Special Case: Small Body (1) in Large Enclosure (2):</b>", styles['SubTopic']))
    content.append(Paragraph(
        "F₁₂ = 1, A₁ << A₂ (so A₂→∞ term vanishes)", styles['BodyText2']))
    content.append(Paragraph(
        "Q₁₂ = ε₁ A₁ σ (T₁⁴ - T₂⁴)", styles['Formula']))
    
    try:
        content.append(Image('/projects/sandbox/diagrams/radiation_exchange.png', width=12*cm, height=8.5*cm))
    except:
        pass
    content.append(Spacer(1, 10))
    
    # 5.7 Radiation Shields
    content.append(Paragraph("5.7 Radiation Shields", styles['TopicTitle']))
    content.append(Paragraph(
        "Radiation shields are thin, highly reflective surfaces placed between two bodies to reduce "
        "radiation heat exchange. They work by adding extra resistance to the radiation network.",
        styles['BodyText2']))
    
    content.append(Paragraph("<b>One Shield Between Two Parallel Plates:</b>", styles['SubTopic']))
    content.append(Paragraph(
        "Without shield: Q = Aσ(T₁⁴-T₂⁴) / (1/ε₁ + 1/ε₂ - 1)", styles['Formula']))
    content.append(Paragraph(
        "With one shield (ε₃): Q = Aσ(T₁⁴-T₂⁴) / [(1/ε₁ + 1/ε₃ - 1) + (1/ε₃ + 1/ε₂ - 1)]", styles['Formula']))
    
    content.append(Paragraph("<b>N Shields (all same emissivity ε_s) between plates of same ε:</b>", styles['SubTopic']))
    content.append(Paragraph(
        "Q_with_shields / Q_without_shields = 1/(N+1)", styles['Formula']))
    content.append(Paragraph(
        "This means N shields reduce heat transfer to 1/(N+1) of the original value!",
        styles['BodyText2']))
    
    try:
        content.append(Image('/projects/sandbox/diagrams/radiation_shield.png', width=13*cm, height=6.5*cm))
    except:
        pass
    content.append(Spacer(1, 8))
    
    content.append(Paragraph(
        "NOTE: Radiation shields are effective because they have LOW emissivity (high reflectivity). "
        "Common materials: Polished aluminum (ε≈0.05), Gold foil (ε≈0.02). "
        "Applications: Thermos flask, spacecraft insulation, furnace walls.",
        styles['Note']))
    
    return content


def build_unit5_examples(styles):
    content = []
    
    # Example 1
    content.append(Paragraph("SOLVED EXAMPLE 1: Stefan-Boltzmann Law", styles['ExampleTitle']))
    content.append(Paragraph(
        "<b>Problem:</b> A black body has a surface area of 0.1 m² and is maintained at 800 K. "
        "Find: (a) Total emissive power (b) Wavelength of maximum emission (c) Total energy emitted per hour.",
        styles['Example']))
    content.append(Paragraph(
        "<b>Solution:</b><br/>"
        "(a) E_b = σT⁴ = 5.67×10⁻⁸ × 800⁴<br/>"
        "E_b = 5.67×10⁻⁸ × 4.096×10¹¹ = <b>23,224 W/m²</b><br/><br/>"
        "(b) λ_max = 2898/T = 2898/800 = <b>3.62 μm</b> (infrared region)<br/><br/>"
        "(c) Q_total = E_b × A × time = 23224 × 0.1 × 3600<br/>"
        "Q_total = <b>8,360,640 J = 8360.6 kJ/hr</b>",
        styles['Example']))
    
    # Example 2
    content.append(Paragraph("SOLVED EXAMPLE 2: Radiation Between Parallel Plates", styles['ExampleTitle']))
    content.append(Paragraph(
        "<b>Problem:</b> Two large parallel plates face each other. Plate 1: T₁=800 K, ε₁=0.8. "
        "Plate 2: T₂=400 K, ε₂=0.6. Find the net radiation heat exchange per unit area.",
        styles['Example']))
    content.append(Paragraph(
        "<b>Solution:</b><br/>"
        "For infinite parallel plates: F₁₂ = 1, A₁ = A₂ = A<br/>"
        "Q/A = σ(T₁⁴-T₂⁴) / (1/ε₁ + 1/ε₂ - 1)<br/>"
        "Q/A = 5.67×10⁻⁸ × (800⁴ - 400⁴) / (1/0.8 + 1/0.6 - 1)<br/>"
        "Q/A = 5.67×10⁻⁸ × (4.096×10¹¹ - 2.56×10¹⁰) / (1.25 + 1.667 - 1)<br/>"
        "Q/A = 5.67×10⁻⁸ × (3.84×10¹¹) / (1.917)<br/>"
        "Q/A = 21,773 / 1.917<br/>"
        "Q/A = <b>11,358 W/m²</b>",
        styles['Example']))
    
    # Example 3
    content.append(Paragraph("SOLVED EXAMPLE 3: Radiation Shield", styles['ExampleTitle']))
    content.append(Paragraph(
        "<b>Problem:</b> In the above problem, a radiation shield with ε₃=0.05 on both sides is "
        "placed between the plates. Find the new heat exchange and percentage reduction.",
        styles['Example']))
    content.append(Paragraph(
        "<b>Solution:</b><br/>"
        "With shield:<br/>"
        "Q/A = σ(T₁⁴-T₂⁴) / [(1/ε₁ + 1/ε₃ - 1) + (1/ε₃ + 1/ε₂ - 1)]<br/>"
        "Q/A = 5.67×10⁻⁸ × (3.84×10¹¹) / [(1/0.8 + 1/0.05 - 1) + (1/0.05 + 1/0.6 - 1)]<br/>"
        "Q/A = 21,773 / [(1.25 + 20 - 1) + (20 + 1.667 - 1)]<br/>"
        "Q/A = 21,773 / [20.25 + 20.667]<br/>"
        "Q/A = 21,773 / 40.917<br/>"
        "Q/A = <b>532 W/m²</b><br/><br/>"
        "Percentage reduction = (11358 - 532)/11358 × 100 = <b>95.3%</b><br/>"
        "The shield reduced radiation by over 95%!",
        styles['Example']))
    
    # Example 4
    content.append(Paragraph("SOLVED EXAMPLE 4: Small Body in Enclosure", styles['ExampleTitle']))
    content.append(Paragraph(
        "<b>Problem:</b> A thermocouple (ε=0.6, diameter=3mm) reads 500°C in a large duct whose "
        "walls are at 350°C. Gas temperature = 500°C. Find the actual gas temperature if "
        "h = 120 W/m²K between gas and thermocouple.",
        styles['Example']))
    content.append(Paragraph(
        "<b>Solution:</b><br/>"
        "At steady state, heat gained by convection = heat lost by radiation<br/>"
        "h(T_gas - T_tc) = εσ(T_tc⁴ - T_wall⁴)<br/>"
        "Since thermocouple reads 500°C = 773 K, T_wall = 623 K<br/>"
        "120(T_gas - 773) = 0.6 × 5.67×10⁻⁸ × (773⁴ - 623⁴)<br/>"
        "120(T_gas - 773) = 3.402×10⁻⁸ × (3.57×10¹¹ - 1.51×10¹¹)<br/>"
        "120(T_gas - 773) = 3.402×10⁻⁸ × 2.06×10¹¹<br/>"
        "120(T_gas - 773) = 7008<br/>"
        "T_gas - 773 = 58.4<br/>"
        "T_gas = <b>831.4 K = 558.4°C</b><br/>"
        "The actual gas temperature is 58°C higher than thermocouple reading due to radiation error!",
        styles['Example']))
    
    # Questions
    content.append(Paragraph("POSSIBLE EXAM QUESTIONS - Unit V", styles['QuestionTitle']))
    questions = [
        "1. Define thermal radiation. Explain how it differs from conduction and convection.",
        "2. State and explain Stefan-Boltzmann Law, Planck's Law, and Wien's Displacement Law.",
        "3. Define: emissivity, absorptivity, reflectivity, transmissivity. State Kirchhoff's Law.",
        "4. What is a black body? Why is it important in radiation studies?",
        "5. Explain the concept of gray body. How does emissivity vary for different surfaces?",
        "6. Define radiation shape factor. State its properties (reciprocity, summation rule).",
        "7. Derive the expression for radiation exchange between two gray bodies using the resistance network.",
        "8. Derive the radiation exchange formula for two infinite parallel plates.",
        "9. Two parallel plates (1m×1m): T₁=1000K, ε₁=0.8 and T₂=500K, ε₂=0.6. Find net heat exchange.",
        "10. What are radiation shields? Derive the formula for heat transfer with N shields.",
        "11. A shield (ε=0.04) is placed between two plates at 800K and 300K (both ε=0.5). Find % reduction in heat transfer.",
        "12. Explain the radiation error in temperature measurement by a thermocouple.",
        "13. A 50mm diameter sphere (ε=0.4) at 800K is inside a room at 300K. Find heat loss by radiation.",
        "14. Derive and explain the electrical analogy for radiation heat transfer.",
    ]
    for q in questions:
        content.append(Paragraph(q, styles['Question']))
    
    return content


# ==================== COVER PAGE & MAIN ====================
def build_cover_page(styles):
    content = []
    content.append(Spacer(1, 3*cm))
    
    title_style = ParagraphStyle(
        name='CoverTitle',
        fontSize=28,
        leading=36,
        alignment=TA_CENTER,
        fontName='Helvetica-Bold',
        textColor=HexColor('#1a237e'),
        spaceAfter=20
    )
    subtitle_style = ParagraphStyle(
        name='CoverSubtitle',
        fontSize=16,
        leading=22,
        alignment=TA_CENTER,
        fontName='Helvetica',
        textColor=HexColor('#283593'),
        spaceAfter=40
    )
    
    content.append(Paragraph("HEAT TRANSFER &<br/>THERMODYNAMICS", title_style))
    content.append(Spacer(1, 1*cm))
    content.append(Paragraph("Complete Study Material", subtitle_style))
    content.append(Spacer(1, 1*cm))
    
    # Table of contents box
    toc_data = [
        ['CONTENTS'],
        ['Unit I: Basic Concepts & First Law of Thermodynamics'],
        ['Unit II: Second Law of Thermodynamics'],
        ['Unit III: Conduction'],
        ['Unit IV: Convection'],
        ['Unit V: Radiation'],
    ]
    t = Table(toc_data, colWidths=[12*cm])
    t.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), HexColor('#1a237e')),
        ('TEXTCOLOR', (0, 0), (-1, 0), white),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (0, 0), 14),
        ('FONTSIZE', (0, 1), (-1, -1), 12),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('GRID', (0, 0), (-1, -1), 1, HexColor('#1a237e')),
        ('BACKGROUND', (0, 1), (-1, -1), HexColor('#e8eaf6')),
        ('TOPPADDING', (0, 0), (-1, -1), 10),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 10),
    ]))
    content.append(t)
    content.append(Spacer(1, 2*cm))
    
    features_style = ParagraphStyle(
        name='Features',
        fontSize=11,
        leading=16,
        alignment=TA_CENTER,
        fontName='Helvetica',
        textColor=HexColor('#37474f')
    )
    content.append(Paragraph(
        "This material includes:<br/>"
        "• Detailed theory with clear explanations for beginners<br/>"
        "• All important formulas highlighted<br/>"
        "• Diagrams and illustrations<br/>"
        "• Solved numerical examples with step-by-step solutions<br/>"
        "• Possible exam questions for each unit",
        features_style))
    
    return content


# ==================== MAIN EXECUTION ====================
def main():
    print("=" * 60)
    print("GENERATING COMPREHENSIVE STUDY MATERIAL PDF")
    print("Heat Transfer & Thermodynamics - All 5 Units")
    print("=" * 60)
    
    # Step 1: Generate diagrams
    print("\n[1/3] Generating diagrams...")
    generate_all_diagrams()
    
    # Step 2: Set up PDF document
    print("[2/3] Building PDF content...")
    output_path = '/projects/sandbox/Heat_Transfer_Thermodynamics_Study_Material.pdf'
    
    doc = SimpleDocTemplate(
        output_path,
        pagesize=A4,
        leftMargin=MARGIN,
        rightMargin=MARGIN,
        topMargin=MARGIN,
        bottomMargin=MARGIN,
        title="Heat Transfer & Thermodynamics - Complete Study Material",
        author="Study Notes"
    )
    
    styles = get_styles()
    
    # Step 3: Build all content
    all_content = []
    
    # Cover page
    all_content.extend(build_cover_page(styles))
    
    # Unit I
    print("  - Unit I: Basic Concepts & First Law...")
    all_content.extend(build_unit1(styles))
    all_content.extend(build_unit1_continued(styles))
    all_content.extend(build_unit1_zeroth_law(styles))
    all_content.extend(build_unit1_examples(styles))
    
    # Unit II
    print("  - Unit II: Second Law of Thermodynamics...")
    all_content.extend(build_unit2(styles))
    all_content.extend(build_unit2_carnot(styles))
    all_content.extend(build_unit2_entropy(styles))
    all_content.extend(build_unit2_examples(styles))
    
    # Unit III
    print("  - Unit III: Conduction...")
    all_content.extend(build_unit3(styles))
    all_content.extend(build_unit3_plane_wall(styles))
    all_content.extend(build_unit3_heat_gen_fins(styles))
    all_content.extend(build_unit3_examples(styles))
    
    # Unit IV
    print("  - Unit IV: Convection...")
    all_content.extend(build_unit4(styles))
    all_content.extend(build_unit4_dimensionless(styles))
    all_content.extend(build_unit4_internal_natural(styles))
    all_content.extend(build_unit4_examples(styles))
    
    # Unit V
    print("  - Unit V: Radiation...")
    all_content.extend(build_unit5(styles))
    all_content.extend(build_unit5_blackbody(styles))
    all_content.extend(build_unit5_exchange_shields(styles))
    all_content.extend(build_unit5_examples(styles))
    
    # Step 4: Build PDF
    print("\n[3/3] Generating PDF file...")
    doc.build(all_content)
    
    # Check file size
    file_size = os.path.getsize(output_path)
    print(f"\n{'=' * 60}")
    print(f"PDF GENERATED SUCCESSFULLY!")
    print(f"Location: {output_path}")
    print(f"File size: {file_size / 1024:.1f} KB")
    print(f"{'=' * 60}")

if __name__ == '__main__':
    main()
