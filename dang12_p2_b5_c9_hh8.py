import sys
from PyQt5.QtWidgets import QApplication, QColorDialog, QMainWindow, QSplitter, QTreeWidget, QSpacerItem, QSizePolicy, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox, QScrollBar, QHeaderView, QMenu, QGridLayout
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols, sqrt, evaluate, Subs, latex, Rational, expand, simplify, integrate
import random
import math
from sympy import Rational
from fractions import Fraction as frac
from random import randint
from PyQt5.QtGui import QTextCursor
from PyQt5.QtGui import QFont
import hashlib
import uuid
import os
from sympy import symbols, Eq, solve
import numpy as np
from PyQt5.QtGui import QIcon
from math import factorial
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QTextDocument
from subprocess import run, CalledProcessError
import shutil
from PyQt5.QtWidgets import QProgressBar
from docx import Document
from PyQt5 import QtGui
import re
import pandas as pd
from PyQt5.QtGui import QPixmap
import subprocess
import platform
import json
from decimal import Decimal, ROUND_HALF_UP
from PyQt5.QtWidgets import QComboBox, QPushButton, QVBoxLayout, QWidget
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QSpinBox, QTreeWidget, QTreeWidgetItem, QCheckBox, QTextEdit, QPushButton, QHBoxLayout
from random import randint, choice, shuffle
from sympy import latex
from fractions import Fraction
from collections import Counter
from random import sample
import re
from math import degrees
from sympy import simplify, collect
from itertools import combinations
import itertools
import time
from datetime import datetime, timedelta


def bt_dang12_p2_b5_c9_hh8(self):
    # Dang 12: Tam giac nhon co hai duong cao BD, CE -> chung minh tam giac ADE dong dang tam giac ABC
    bc = random.choice([8, 10, 12, 14, 16])
    de = bc // 2

    tikz_code = (
        "\\begin{center}\n"
        "\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
        "\\coordinate (A) at (1.5,3.2);\n"
        "\\coordinate (B) at (0,0);\n"
        "\\coordinate (C) at (4.6,0);\n"
        "\\coordinate (D) at (3.05,1.6);\n"
        "\\coordinate (E) at (0.85,1.81);\n"
        "\\coordinate (H) at (intersection of B--D and C--E);\n"
        "\\draw[line width=1pt] (A)--(B)--(C)--cycle (B)--(D) (C)--(E) (D)--(E);\n"
        "\\fill (A) circle (1pt) node[above] {$A$};\n"
        "\\fill (B) circle (1pt) node[below left] {$B$};\n"
        "\\fill (C) circle (1pt) node[below right] {$C$};\n"
        "\\fill (D) circle (1pt) node[above right] {$D$};\n"
        "\\fill (E) circle (1pt) node[above left] {$E$};\n"
        "\\fill (H) circle (1pt) node[below] {$H$};\n"
        "\\end{tikzpicture}\n"
        "\\end{center}"
    )

    noidungcauhoi = (
        "Cho $\\triangle ABC$ nhọn ($AB < AC$) có hai đường cao $BD$ và $CE$ cắt nhau tại $H$ ($D \\in AC, E \\in AB$). Biết cạnh $BC = %s\\text{ cm}$ (như hình vẽ).\\"
        "%s" % (bc, tikz_code)
    )

    nb_da_1_d = "\\True $\\triangle ADB \\backsim \\triangle AEC$ theo trường hợp góc -- góc (g.g)"
    nb_da_1_s = "$\\triangle ADB \\backsim \\triangle ACE$ theo trường hợp góc -- góc (g.g)"
    list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
    loigiai_nb_1_d = "Hai tam giác vuông $ADB$ (vuông tại $D$) và $AEC$ (vuông tại $E$) có góc nhọn $\\widehat{A}$ chung nên $\\triangle ADB \\backsim \\triangle AEC$ (g.g). Vậy phát biểu đúng."
    loigiai_nb_1_s = "Vì $\\widehat{ADB} = \\widehat{AEC} = 90^\\circ$ nên đỉnh $D$ tương ứng với đỉnh $E$. Do đó $\\triangle ADB \\backsim \\triangle AEC$, không phải $\\triangle ACE$. Vậy phát biểu sai."

    th_da_1_d = "\\True Hệ thức $AE \\cdot AB = AD \\cdot AC$ luôn đúng"
    th_da_1_s = "Hệ thức $AE \\cdot AC = AD \\cdot AB$ luôn đúng"
    list_th_da_1 = [th_da_1_d, th_da_1_s]
    loigiai_th_1_d = "Từ $\\triangle ADB \\backsim \\triangle AEC$ suy ra $\\dfrac{AD}{AE} = \\dfrac{AB}{AC} \\Rightarrow AE \\cdot AB = AD \\cdot AC$. Vậy phát biểu đúng."
    loigiai_th_1_s = "Từ $\\triangle ADB \\backsim \\triangle AEC$ ta có $\\dfrac{AD}{AE} = \\dfrac{AB}{AC} \\Rightarrow AE \\cdot AB = AD \\cdot AC$, không phải $AE \\cdot AC = AD \\cdot AB$. Vậy phát biểu sai."

    vd_da_1_d = "\\True $\\triangle ADE \\backsim \\triangle ABC$ theo trường hợp cạnh -- góc -- cạnh (c.g.c)"
    vd_da_1_s = "$\\triangle AED \\backsim \\triangle ABC$ theo trường hợp cạnh -- góc -- cạnh (c.g.c)"
    list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
    loigiai_vd_1_d = "Xét $\\triangle ADE$ và $\\triangle ABC$ có góc $\\widehat{A}$ chung và $\\dfrac{AD}{AB} = \\dfrac{AE}{AC}$ (vì $AD \\cdot AC = AE \\cdot AB$) nên $\\triangle ADE \\backsim \\triangle ABC$ (c.g.c). Vậy phát biểu đúng."
    loigiai_vd_1_s = "Ta có $\\dfrac{AD}{AB} = \\dfrac{AE}{AC}$ nên đỉnh $D$ tương ứng với $B$ và $E$ tương ứng với $C$. Vậy $\\triangle ADE \\backsim \\triangle ABC$, không phải $\\triangle AED$. Phát biểu sai."

    vdc_da_1_d = "\\True Nếu $\\widehat{BAC} = 60^\\circ$ thì độ dài đoạn thẳng $DE$ bằng $%s\\text{ cm}$" % de
    vdc_da_1_s = "Nếu $\\widehat{BAC} = 60^\\circ$ thì độ dài đoạn thẳng $DE$ bằng $%s\\text{ cm}$" % (bc - 2)
    list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
    loigiai_vdc_1_d = "Khi $\\widehat{BAC} = 60^\\circ$, trong $\\triangle ADB$ vuông tại $D$ có $\\widehat{ABD} = 30^\\circ$ nên $AD = \\dfrac{1}{2}AB$. Do $\\triangle ADE \\backsim \\triangle ABC$ nên $\\dfrac{DE}{BC} = \\dfrac{AD}{AB} = \\dfrac{1}{2} \\Rightarrow DE = \\dfrac{%s}{2} = %s\\text{ cm}$. Vậy phát biểu đúng." % (bc, de)
    loigiai_vdc_1_s = "Khi $\\widehat{BAC} = 60^\\circ$ thì $\\dfrac{AD}{AB} = \\dfrac{1}{2}$, suy ra $DE = \\dfrac{1}{2}BC = %s\\text{ cm}$. Vậy phát biểu sai." % de

    def count_true_answers(answers):
        return sum('\\True' in ans for ans in answers)

    while True:
        nb_da_1 = random.choice(list_nb_da_1)
        th_da_1 = random.choice(list_th_da_1)
        vd_da_1 = random.choice(list_vd_da_1)
        vdc_da_1 = random.choice(list_vdc_da_1)
        answers = [nb_da_1, th_da_1, vd_da_1, vdc_da_1]
        if 1 <= count_true_answers(answers) <= 3:
            break

    loigiai_nb_1 = loigiai_nb_1_d if '\\True' in nb_da_1 else loigiai_nb_1_s
    loigiai_th_1 = loigiai_th_1_d if '\\True' in th_da_1 else loigiai_th_1_s
    loigiai_vd_1 = loigiai_vd_1_d if '\\True' in vd_da_1 else loigiai_vd_1_s
    loigiai_vdc_1 = loigiai_vdc_1_d if '\\True' in vdc_da_1 else loigiai_vdc_1_s

    list_nb_1 = [nb_da_1]
    list_th_1 = [th_da_1]
    list_vd_1 = [vd_da_1]
    list_vdc_1 = [vdc_da_1]

    combined_nb = list(zip(list_nb_1, [loigiai_nb_1]))
    combined_th = list(zip(list_th_1, [loigiai_th_1]))
    combined_vd = list(zip(list_vd_1, [loigiai_vd_1]))
    combined_vdc = list(zip(list_vdc_1, [loigiai_vdc_1]))

    random.shuffle(combined_nb)
    random.shuffle(combined_th)
    random.shuffle(combined_vd)
    random.shuffle(combined_vdc)

    shuffled_answers_nb, shuffled_solutions_nb = zip(*combined_nb)
    shuffled_answers_th, shuffled_solutions_th = zip(*combined_th)
    shuffled_answers_vd, shuffled_solutions_vd = zip(*combined_vd)
    shuffled_answers_vdc, shuffled_solutions_vdc = zip(*combined_vdc)

    content = ('\\begin{minipage}{\\textwidth} \n'
               '\\begin{ex}\n' + str(noidungcauhoi) + '\n'
               '\\choiceTFn \n'
               '{' + str(shuffled_answers_nb[0]) + '}\n'
               '{' + str(shuffled_answers_th[0]) + '}\n'
               '{' + str(shuffled_answers_vd[0]) + '}\n'
               '{' + str(shuffled_answers_vdc[0]) + '}\n'
               '\\loigiai{ \n'
               '\\begin{enumEX}[a)]{1} \n'
               '\\item ' + str(shuffled_solutions_nb[0]) + '\n'
               '\\item ' + str(shuffled_solutions_th[0]) + '\n'
               '\\item ' + str(shuffled_solutions_vd[0]) + '\n'
               '\\item ' + str(shuffled_solutions_vdc[0]) + '\n'
               '\\end{enumEX}} \n'
               '\\end{ex}\n \\end{minipage}\n\n')
    return content
