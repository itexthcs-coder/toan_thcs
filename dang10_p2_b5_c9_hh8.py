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


def bt_dang10_p2_b5_c9_hh8(self):
    # Dang 10: Duong trung binh, trong tam G va hinh dong dang phoi canh tam G
    s_abc = random.choice([24, 36, 48, 60])
    s_gef = s_abc // 12
    bc = random.choice([10, 12, 14, 16])
    ef = bc // 2

    tikz_code = (
        "\\begin{center}\n"
        "\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
        "\\coordinate (A) at (2,3.3);\n"
        "\\coordinate (B) at (0,0);\n"
        "\\coordinate (C) at (4.8,0);\n"
        "\\coordinate (E) at ($(A)!0.5!(B)$);\n"
        "\\coordinate (F) at ($(A)!0.5!(C)$);\n"
        "\\coordinate (G) at (intersection of B--F and C--E);\n"
        "\\draw[line width=1pt] (A)--(B)--(C)--cycle (E)--(F) (B)--(F) (C)--(E);\n"
        "\\fill (A) circle (1pt) node[above] {$A$};\n"
        "\\fill (B) circle (1pt) node[below left] {$B$};\n"
        "\\fill (C) circle (1pt) node[below right] {$C$};\n"
        "\\fill (E) circle (1pt) node[left] {$E$};\n"
        "\\fill (F) circle (1pt) node[right] {$F$};\n"
        "\\fill (G) circle (1pt) node[below] {$G$};\n"
        "\\end{tikzpicture}\n"
        "\\end{center}"
    )

    noidungcauhoi = (
        "Cho $\\triangle ABC$ có diện tích bằng $%s\\text{ cm}^2$ và cạnh $BC = %s\\text{ cm}$. Gọi $E, F$ lần lượt là trung điểm của $AB, AC$; hai đường trung tuyến $BF$ và $CE$ cắt nhau tại trọng tâm $G$ (như hình vẽ).\\"
        "%s" % (s_abc, bc, tikz_code)
    )

    nb_da_1_d = "\\True Đoạn thẳng $EF$ song song với $BC$ và có độ dài bằng $%s\\text{ cm}$" % ef
    nb_da_1_s = "Đoạn thẳng $EF$ song song với $BC$ và có độ dài bằng $%s\\text{ cm}$" % (bc * 2)
    list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
    loigiai_nb_1_d = "Vì $E, F$ lần lượt là trung điểm của $AB, AC$ nên $EF$ là đường trung bình của $\\triangle ABC$. Do đó $EF // BC$ và $EF = \\dfrac{1}{2}BC = \\dfrac{%s}{2} = %s\\text{ cm}$. Vậy phát biểu đúng." % (bc, ef)
    loigiai_nb_1_s = "$EF$ là đường trung bình của $\\triangle ABC$ nên $EF = \\dfrac{1}{2}BC = %s\\text{ cm}$, không phải gấp đôi $BC$. Vậy phát biểu sai." % ef

    th_da_1_d = "\\True $\\triangle GEF$ là hình đồng dạng phối cảnh tâm $G$ của $\\triangle GBC$ với tỉ số $\\dfrac{1}{2}$"
    th_da_1_s = "$\\triangle GEF$ là hình đồng dạng phối cảnh tâm $G$ của $\\triangle GBC$ với tỉ số $2$"
    list_th_da_1 = [th_da_1_d, th_da_1_s]
    loigiai_th_1_d = "Vì $G$ là trọng tâm $\\triangle ABC$ nên $GE = \\dfrac{1}{2}GC$ và $GF = \\dfrac{1}{2}GB$, đồng thời $EF = \\dfrac{1}{2}BC$. Các đường thẳng $EC, FB$ nối các đỉnh tương ứng cùng đi qua $G$. Do đó $\\triangle GEF$ là hình đồng dạng phối cảnh tâm $G$ của $\\triangle GBC$ với tỉ số $\\dfrac{1}{2}$. Vậy phát biểu đúng."
    loigiai_th_1_s = "Tỉ số đồng dạng của $\\triangle GEF$ và $\\triangle GBC$ là $\\dfrac{EF}{BC} = \\dfrac{1}{2}$, không phải $2$. Vậy phát biểu sai."

    vd_da_1_d = "\\True Hai điểm $B$ và $F$ nằm khác phía đối với trọng tâm $G$"
    vd_da_1_s = "Hai điểm $B$ và $F$ nằm cùng phía đối với trọng tâm $G$"
    list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
    loigiai_vd_1_d = "Vì trọng tâm $G$ nằm trên đoạn trung tuyến $BF$ (nằm giữa $B$ và $F$) nên $B$ và $F$ nằm khác phía đối với $G$. Vậy phát biểu đúng."
    loigiai_vd_1_s = "Điểm $G$ nằm giữa $B$ và $F$ trên đường trung tuyến $BF$ nên $B$ và $F$ nằm khác phía đối với $G$. Vậy phát biểu sai."

    vdc_da_1_d = "\\True Diện tích của $\\triangle GEF$ bằng $%s\\text{ cm}^2$" % s_gef
    vdc_da_1_s = "Diện tích của $\\triangle GEF$ bằng $%s\\text{ cm}^2$" % (s_abc // 6)
    list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
    loigiai_vdc_1_d = "Ta có $S_{GBC} = \\dfrac{1}{3}S_{ABC} = \\dfrac{%s}{3} = %s\\text{ cm}^2$. Vì $\\triangle GEF \\backsim \\triangle GBC$ theo tỉ số $\\dfrac{1}{2}$ nên $S_{GEF} = \\left(\\dfrac{1}{2}\\right)^2 S_{GBC} = \\dfrac{1}{4} \\cdot %s = %s\\text{ cm}^2$. Vậy phát biểu đúng." % (s_abc, s_abc // 3, s_abc // 3, s_gef)
    loigiai_vdc_1_s = "Ta có $S_{GEF} = \\dfrac{1}{4}S_{GBC} = \\dfrac{1}{4} \\cdot \\dfrac{1}{3}S_{ABC} = \\dfrac{%s}{12} = %s\\text{ cm}^2 \\neq %s\\text{ cm}^2$. Vậy phát biểu sai." % (s_abc, s_gef, s_abc // 6)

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
