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


def bt_dang17_p2_b5_c9_hh8(self):
    # Dang 17: Ung dung thuc te do chieu rong khuc song
    k = random.choice([3, 4, 5])
    cd = random.choice([12, 15, 18])
    bc = cd * k
    de = random.choice([8, 10, 12])
    ab = de * k
    ab_sai = de * (k + 1)

    tikz_code = (
        "\\begin{center}\n"
        "\\begin{tikzpicture}[scale=0.85, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
        "\\coordinate (B) at (0,0);\n"
        "\\coordinate (A) at (0,2.7);\n"
        "\\coordinate (C) at (3.6,0);\n"
        "\\coordinate (D) at (4.8,0);\n"
        "\\coordinate (E) at (4.8,-0.9);\n"
        "\\draw[line width=1pt] (A)--(B)--(D)--(E) (A)--(E);\n"
        "\\draw[line width=1pt] (0,0.25)--(0.25,0.25)--(0.25,0);\n"
        "\\draw[line width=1pt] (4.8,-0.25)--(4.55,-0.25)--(4.55,0);\n"
        "\\fill (A) circle (1pt) node[above left] {$A$};\n"
        "\\fill (B) circle (1pt) node[below left] {$B$};\n"
        "\\fill (C) circle (1pt) node[above right] {$C$};\n"
        "\\fill (D) circle (1pt) node[above right] {$D$};\n"
        "\\fill (E) circle (1pt) node[below right] {$E$};\n"
        "\\end{tikzpicture}\n"
        "\\end{center}"
    )

    noidungcauhoi = (
        "Để đo chiều rộng $AB$ của một khúc sông mà không cần sang bờ bên kia, nhóm học sinh chọn điểm $C$ cùng bờ với $B$ sao cho $BC \\perp AB$. Trên tia đối của tia $BC$ lấy điểm $D$, rồi kẻ $DE \\perp BD$ sao cho ba điểm $A, C, E$ thẳng hàng (như hình vẽ). Đo được $BC = %s\\text{ m}$, $CD = %s\\text{ m}$ và $DE = %s\\text{ m}$.\\"
        "%s" % (bc, cd, de, tikz_code)
    )

    nb_da_1_d = "\\True Điểm $C$ là tâm phối cảnh của hai đoạn thẳng $AB$ và $DE$"
    nb_da_1_s = "Điểm $B$ là tâm phối cảnh của hai đoạn thẳng $AB$ và $DE$"
    list_nb_da_1 = [nb_da_1_d, nb_da_1_s]
    loigiai_nb_1_d = "Vì hai đường thẳng $AE$ và $BD$ nối các đầu mút tương ứng của hai đoạn thẳng song song $AB$ và $DE$ cùng đi qua điểm $C$ nên $C$ là tâm phối cảnh của $AB$ và $DE$. Vậy phát biểu đúng."
    loigiai_nb_1_s = "Đường thẳng $AE$ không đi qua $B$ mà đi qua $C$, nên $C$ mới là tâm phối cảnh của hai đoạn thẳng $AB$ và $DE$. Vậy phát biểu sai."

    th_da_1_d = "\\True Hai tam giác vuông $\\triangle ABC$ và $\\triangle EDC$ đồng dạng với nhau"
    th_da_1_s = "Hai tam giác vuông $\\triangle ABC$ và $\\triangle ECD$ đồng dạng với nhau"
    list_th_da_1 = [th_da_1_d, th_da_1_s]
    loigiai_th_1_d = "Hai tam giác vuông $ABC$ (vuông tại $B$) và $EDC$ (vuông tại $D$) có $\\widehat{ACB} = \\widehat{ECD}$ (hai góc đối đỉnh) nên $\\triangle ABC \\backsim \\triangle EDC$ (g.g). Vậy phát biểu đúng."
    loigiai_th_1_s = "Đỉnh góc vuông $B$ tương ứng với đỉnh góc vuông $D$, nên phải viết đúng thứ tự đỉnh là $\\triangle ABC \\backsim \\triangle EDC$, không phải $\\triangle ECD$. Vậy phát biểu sai."

    vd_da_1_d = "\\True Tỉ số đồng dạng của $\\triangle ABC$ và $\\triangle EDC$ là $%s$" % k
    vd_da_1_s = "Tỉ số đồng dạng của $\\triangle ABC$ và $\\triangle EDC$ là $\\dfrac{1}{%s}$" % k
    list_vd_da_1 = [vd_da_1_d, vd_da_1_s]
    loigiai_vd_1_d = "Tỉ số đồng dạng của $\\triangle ABC$ và $\\triangle EDC$ là $k = \\dfrac{BC}{DC} = \\dfrac{%s}{%s} = %s$. Vậy phát biểu đúng." % (bc, cd, k)
    loigiai_vd_1_s = "Tỉ số đồng dạng của $\\triangle ABC$ và $\\triangle EDC$ là $\\dfrac{BC}{DC} = \\dfrac{%s}{%s} = %s$, không phải $\\dfrac{1}{%s}$. Vậy phát biểu sai." % (bc, cd, k, k)

    vdc_da_1_d = "\\True Chiều rộng $AB$ của khúc sông là $%s\\text{ m}$" % ab
    vdc_da_1_s = "Chiều rộng $AB$ của khúc sông là $%s\\text{ m}$" % ab_sai
    list_vdc_da_1 = [vdc_da_1_d, vdc_da_1_s]
    loigiai_vdc_1_d = "Từ $\\triangle ABC \\backsim \\triangle EDC$ suy ra $\\dfrac{AB}{ED} = %s \\Rightarrow AB = %s \\cdot %s = %s\\text{ m}$. Vậy phát biểu đúng." % (k, k, de, ab)
    loigiai_vdc_1_s = "Ta có $AB = %s \\cdot DE = %s \\cdot %s = %s\\text{ m} \\neq %s\\text{ m}$. Vậy phát biểu sai." % (k, k, de, ab, ab_sai)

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
