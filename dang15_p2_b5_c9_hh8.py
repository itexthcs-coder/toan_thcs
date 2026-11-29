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


def bt_dang15_p2_b5_c9_hh8(self):
    # Dang 15: Hinh binh hanh ABCD, E tren tia doi BA -> hai cap tam giac dong dang
    ab = random.choice([8, 10, 12])
    be = 3 * ab // 2
    ea = ab + be
    bc = random.choice([10, 15])
    bf = 3 * bc // 5
    fc = bc - bf

    tikz_code = (
        "\\begin{center}\n"
        "\\begin{tikzpicture}[scale=0.8, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
        "\\coordinate (A) at (0,0);\n"
        "\\coordinate (B) at (2.4,0);\n"
        "\\coordinate (E) at (6,0);\n"
        "\\coordinate (D) at (0.8,2.2);\n"
        "\\coordinate (C) at (3.2,2.2);\n"
        "\\coordinate (F) at (intersection of E--D and B--C);\n"
        "\\coordinate (G) at (intersection of E--D and A--C);\n"
        "\\draw[line width=1pt] (A)--(D)--(C)--(B)--cycle (B)--(E) (E)--(D) (A)--(C);\n"
        "\\fill (A) circle (1pt) node[below left] {$A$};\n"
        "\\fill (B) circle (1pt) node[below] {$B$};\n"
        "\\fill (E) circle (1pt) node[below right] {$E$};\n"
        "\\fill (D) circle (1pt) node[above left] {$D$};\n"
        "\\fill (C) circle (1pt) node[above right] {$C$};\n"
        "\\fill (F) circle (1pt) node[above right] {$F$};\n"
        "\\fill (G) circle (1pt) node[above] {$G$};\n"
        "\\end{tikzpicture}\n"
        "\\end{center}"
    )

    noidungcauhoi = (
        "Cho hình bình hành $ABCD$ có $AB = %s\\text{ cm}$, $BC = %s\\text{ cm}$. Trên tia đối của tia $BA$ lấy điểm $E$ sao cho $BE = %s\\text{ cm}$. Đường thẳng $ED$ cắt $BC$ tại $F$ và cắt đường chéo $AC$ tại $G$ (như hình vẽ).\\"
        "%s" % (ab, bc, be, tikz_code)
    )

    nb_da_1_d = "\\True $\\triangle EBF \\backsim \\triangle EAD$ theo tỉ số đồng dạng $\\dfrac{3}{5}$"
    nb_da_1_s = "$\\triangle EBF \\backsim \\triangle EAD$ theo tỉ số đồng dạng $\\dfrac{3}{2}$"
    list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
    loigiai_nb_1_d = "Vì $ABCD$ là hình bình hành nên $BF // AD$, suy ra $\\triangle EBF \\backsim \\triangle EAD$ theo tỉ số $\\dfrac{EB}{EA} = \\dfrac{%s}{%s + %s} = \\dfrac{%s}{%s} = \\dfrac{3}{5}$. Vậy phát biểu đúng." % (be, be, ab, be, ea)
    loigiai_nb_1_s = "Tỉ số đồng dạng của $\\triangle EBF$ và $\\triangle EAD$ là $\\dfrac{EB}{EA} = \\dfrac{%s}{%s} = \\dfrac{3}{5}$, không phải $\\dfrac{EB}{BA} = \\dfrac{3}{2}$. Vậy phát biểu sai." % (be, ea)

    th_da_1_d = "\\True Độ dài đoạn thẳng $BF$ bằng $%s\\text{ cm}$" % bf
    th_da_1_s = "Độ dài đoạn thẳng $BF$ bằng $%s\\text{ cm}$" % fc
    list_th_da_1 = [th_da_1_d, th_da_1_s]
    loigiai_th_1_d = "Từ $\\triangle EBF \\backsim \\triangle EAD$ và $AD = BC = %s\\text{ cm}$ suy ra $\\dfrac{BF}{AD} = \\dfrac{3}{5} \\Rightarrow BF = \\dfrac{3}{5} \\cdot %s = %s\\text{ cm}$. Vậy phát biểu đúng." % (bc, bc, bf)
    loigiai_th_1_s = "Ta có $BF = \\dfrac{3}{5}AD = \\dfrac{3}{5} \\cdot %s = %s\\text{ cm} \\neq %s\\text{ cm}$. Vậy phát biểu sai." % (bc, bf, fc)

    vd_da_1_d = "\\True $\\triangle GFC \\backsim \\triangle GDA$ theo trường hợp góc -- góc (g.g)"
    vd_da_1_s = "$\\triangle GFC \\backsim \\triangle GAD$ theo trường hợp góc -- góc (g.g)"
    list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
    loigiai_vd_1_d = "Vì $FC // AD$ nên $\\widehat{GFC} = \\widehat{GDA}$ và $\\widehat{GCF} = \\widehat{GAD}$ (các cặp góc so le trong), suy ra $\\triangle GFC \\backsim \\triangle GDA$ (g.g). Vậy phát biểu đúng."
    loigiai_vd_1_s = "Vì $FC // AD$ nên đỉnh $F$ tương ứng với $D$ và $C$ tương ứng với $A$, do đó $\\triangle GFC \\backsim \\triangle GDA$, không phải $\\triangle GAD$. Vậy phát biểu sai."

    vdc_da_1_d = "\\True Tỉ số $\\dfrac{GC}{GA}$ bằng $\\dfrac{2}{5}$"
    vdc_da_1_s = "Tỉ số $\\dfrac{GC}{GA}$ bằng $\\dfrac{3}{5}$"
    list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
    loigiai_vdc_1_d = "Ta có $FC = BC - BF = %s - %s = %s\\text{ cm}$. Từ $\\triangle GFC \\backsim \\triangle GDA$ suy ra $\\dfrac{GC}{GA} = \\dfrac{FC}{AD} = \\dfrac{%s}{%s} = \\dfrac{2}{5}$. Vậy phát biểu đúng." % (bc, bf, fc, fc, bc)
    loigiai_vdc_1_s = "Tỉ số $\\dfrac{GC}{GA} = \\dfrac{FC}{AD} = \\dfrac{%s}{%s} = \\dfrac{2}{5}$, không phải $\\dfrac{3}{5}$. Vậy phát biểu sai." % (fc, bc)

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
