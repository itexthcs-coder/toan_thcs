import sys
from PyQt5.QtWidgets import QApplication, QColorDialog, QMainWindow, QSplitter, QTreeWidget, QSpacerItem, QSizePolicy, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox, QScrollBar, QHeaderView, QMenu, QGridLayout
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols,sqrt,evaluate,Subs,latex, Rational, expand, simplify, integrate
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
import shutil
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTableWidget, QTableWidgetItem, QVBoxLayout, QWidget
from PyQt5.QtCore import Qt
import qrcode
import json
import glob
import os
import platform
import subprocess
import hashlib
import base64
from datetime import datetime, timedelta
from PyQt5.QtWidgets import (QApplication, QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox)
from sympy import symbols, solve, Lt
import re
import pyperclip
import warnings
warnings.filterwarnings("ignore", category=FutureWarning)


def _fmt_dec(val):
    s = format(val.normalize(), 'f')
    if '.' in s:
        s = s.rstrip('0').rstrip('.')
    return s.replace('.', ',')


def _p4_wrap(noidungcauhoi, loigiai):
    return ('\\begin{minipage}{\\textwidth} \n' +
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n' +
            '\\end{ex}\n \\end{minipage} \n\n')
def bt_dang17_p4_b3_c8_hh6(self):
    c1 = random.choice([2, 3, 4])
    am = random.choice([14, 15, 16])
    v1 = c1 + am
    c2 = random.choice([2, 3, 5])
    mb = random.choice([12, 13, 15])
    v2 = c2 + mb
    ab = am + mb
    add_cm = random.choice([4, 6, 8])
    new_ab_cm = ab + add_cm
    new_ab_m = Decimal(str(new_ab_cm)) / Decimal('100')
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\draw[line width=1.4pt] (0.5,1.0)--(5.5,1.0);\n'
        '\\fill (0.5,1.0) circle (1.2pt) node[above] {$A$};\n'
        '\\fill (3.2,1.0) circle (1.2pt) node[above] {$M$};\n'
        '\\fill (5.5,1.0) circle (1.2pt) node[above] {$B$};\n'
        '\\draw[line width=0.8pt] (0.2,0.1)--(3.5,0.1)--(3.5,0.6)--(0.2,0.6)--cycle;\n'
        '\\draw[line width=0.7pt, dashed] (0.5,1.0)--(0.5,0.6);\n'
        '\\draw[line width=0.7pt, dashed] (3.2,1.0)--(3.2,0.6);\n'
        '\\node[below] at (1.85,0.55) {Lần đo 1};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )
    noidungcauhoi = (
        'Để đo chiều dài một thanh nẹp thẳng $AB$ dài hơn một chiếc thước thẳng bị gãy đầu vạch $0$, bác thợ mộc đánh dấu điểm $M$ nằm giữa $A$ và $B$ (như hình vẽ minh họa lần đo thứ nhất). '
        'Ở lần đo thứ nhất, đầu $A$ trùng vạch $%d\\text{ cm}$ và điểm $M$ trùng vạch $%d\\text{ cm}$. Ở lần đo thứ hai, điểm $M$ trùng vạch $%d\\text{ cm}$ và đầu $B$ trùng vạch $%d\\text{ cm}$.\\\\\n%s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tính độ dài hai đoạn $AM, MB$ và chiều dài thanh nẹp $AB$ (đơn vị: $\\text{cm}$).\n'
        '\\item Nếu bác thợ mộc ghép nối thẳng hàng thêm một đoạn nẹp dài $%d\\text{ cm}$ vào đầu $B$ (tại điểm $C$ sao cho $B$ nằm giữa $M$ và $C$), tính tổng chiều dài thanh nẹp mới $AC$ theo đơn vị $\\text{cm}$ và đổi sang đơn vị mét.\n'
        '\\end{enumEX}'
    ) % (c1, v1, c2, v2, tikz, add_cm)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Vì đầu mút đặt ở các vạch khác $0$ nên:\\\\\n'
        '- $AM = %d - %d = %d\\text{ (cm)}$.\\\\\n'
        '- $MB = %d - %d = %d\\text{ (cm)}$.\\\\\n'
        'Vì điểm $M$ nằm giữa $A$ và $B$ nên chiều dài thanh nẹp $AB$ là: $AB = AM + MB = %d + %d = %d\\text{ (cm)}$.\n'
        '\\item Khi ghép thẳng hàng thêm đoạn $BC = %d\\text{ cm}$ vào đầu $B$ (điểm $B$ nằm giữa $A$ và $C$), tổng chiều dài thanh nẹp mới là:\\\\\n'
        '$AC = AB + BC = %d + %d = %d\\text{ (cm)}$.\\\\\n'
        'Đổi sang đơn vị mét: $%d\\text{ cm} = %s\\text{ m}$.\n'
        '\\end{enumEX}'
    ) % (v1, c1, am, v2, c2, mb, am, mb, ab, add_cm, ab, add_cm, new_ab_cm, new_ab_cm, _fmt_dec(new_ab_m))
    return _p4_wrap(noidungcauhoi, loigiai)
