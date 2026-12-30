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


def bt_dang16_p4_b4_c8_hh6(self):
    # Real-world 1: Bap benh go (H.8.35 SGK tr.55)
    L_10 = random.choice([24, 28, 30, 32, 36])
    L_m = Decimal(str(L_10)) / Decimal('10')
    L_cm = L_10 * 10
    half_cm = L_cm // 2
    half_m = L_m / Decimal('2')
    c1 = random.choice([30, 40, 50])
    c2 = random.choice([10, 20])
    rem_cm = L_cm - c1 - c2
    new_half = rem_cm // 2
    shift = (c1 - c2) // 2
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (0,0.9);\n'
        '\\coordinate (M) at (3,0.9);\n'
        '\\coordinate (B) at (6,0.9);\n'
        '\\draw[line width=1.4pt] (A)--(B);\n'
        '\\draw[line width=1pt] (2.6,0)--(3.4,0)--(3,0.9)--cycle;\n'
        '\\draw[line width=1pt] (-0.3,0)--(6.3,0);\n'
        '\\fill (A) circle (1.2pt) node[above] {$A$};\n'
        '\\fill (M) circle (1.2pt) node[above] {$M$};\n'
        '\\fill (B) circle (1.2pt) node[above] {$B$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )
    noidungcauhoi = (
        'Để làm một chiếc bập bênh trong sân chơi (như hình vẽ), người ta dùng một thanh gỗ thẳng $AB$ dài $%s\\text{ m}$ gắn cố định lên một trục đỡ tại trung điểm $M$ của thanh gỗ.\\\n%s'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Hỏi điểm gắn trục $M$ cách mỗi đầu thanh gỗ $A, B$ bao nhiêu mét và bao nhiêu xăng-ti-mét?\n'
        '\\item Để phù hợp với kích thước sân chơi mới, bác thợ mộc cưa bớt $%d\\text{ cm}$ ở đầu $A$ và cưa bớt $%d\\text{ cm}$ ở đầu $B$. Hỏi trục đỡ mới phải gắn tại điểm $M\'$ cách đầu $A$ ban đầu bao nhiêu xăng-ti-mét và dịch chuyển về phía nào bao nhiêu xăng-ti-mét so với vị trí trục cũ $M$?\n'
        '\\end{enumEX}'
    ) % (_fmt_dec(L_m), tikz, c1, c2)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Vì $M$ là trung điểm của thanh gỗ $AB$ nên khoảng cách từ trục $M$ đến mỗi đầu thanh gỗ là:\\\n'
        '$MA = MB = \\dfrac{%s}{2} = %s\\text{ (m)}$.\\\n'
        'Đổi $%s\\text{ m} = %d\\text{ cm}$. Vậy điểm gắn trục $M$ cách mỗi đầu $%s\\text{ m}$ (hay $%d\\text{ cm}$).\n'
        '\\item Đổi $AB = %s\\text{ m} = %d\\text{ cm}$. Phần thanh gỗ còn lại $A\'B\'$ có độ dài là:\\\n'
        '$A\'B\' = %d - %d - %d = %d\\text{ (cm)}$.\\\n'
        'Trung điểm mới $M\'$ của đoạn $A\'B\'$ cách đầu $A\'$ một khoảng là: $A\'M\' = \\dfrac{%d}{2} = %d\\text{ (cm)}$.\\\n'
        'Khoảng cách từ đầu $A$ ban đầu đến điểm $M\'$ là: $AM\' = AA\' + A\'M\' = %d + %d = %d\\text{ (cm)}$.\\\n'
        'Vì $AM\' = %d\\text{ cm} > %d\\text{ cm} = AM$ nên trục đỡ mới $M\'$ phải dịch chuyển về phía đầu $B$ một khoảng bằng: $%d - %d = %d\\text{ (cm)}$.\n'
        '\\end{enumEX}'
    ) % (_fmt_dec(L_m), _fmt_dec(half_m), _fmt_dec(half_m), half_cm, _fmt_dec(half_m), half_cm, _fmt_dec(L_m), L_cm, L_cm, c1, c2, rem_cm, rem_cm, new_half, c1, new_half, c1 + new_half, c1 + new_half, half_cm, c1 + new_half, half_cm, shift)
    return _p4_wrap(noidungcauhoi, loigiai)
