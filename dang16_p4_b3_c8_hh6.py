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
def bt_dang16_p4_b3_c8_hh6(self):
    ab_10 = random.choice([12, 15, 18])
    bc_10 = random.choice([14, 16, 20])
    cd_10 = random.choice([15, 18, 22])
    de_10 = random.choice([11, 13, 15])
    ab_d = Decimal(str(ab_10)) / Decimal('10')
    bc_d = Decimal(str(bc_10)) / Decimal('10')
    cd_d = Decimal(str(cd_10)) / Decimal('10')
    de_d = Decimal(str(de_10)) / Decimal('10')
    add_len = bc_d + cd_d + de_d
    tot_len = ab_d + add_len
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (0.5,1.2);\n'
        '\\coordinate (B) at (2.1,2.2);\n'
        '\\coordinate (C) at (4.4,1.9);\n'
        '\\coordinate (D) at (2.4,0.3);\n'
        '\\coordinate (E) at (4.1,0.7);\n'
        '\\draw[line width=1.4pt] (A)--(B);\n'
        '\\draw[line width=0.9pt, dashed] (B)--(C)--(D)--(E);\n'
        '\\fill (A) circle (1.5pt) node[left] {$A$};\n'
        '\\fill (B) circle (1.5pt) node[above] {$B$};\n'
        '\\fill (C) circle (1.5pt) node[right] {$C$};\n'
        '\\fill (D) circle (1.5pt) node[below] {$D$};\n'
        '\\fill (E) circle (1.5pt) node[right] {$E$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )
    noidungcauhoi = (
        'Có $5$ hòn đảo biểu thị bởi $5$ điểm $A, B, C, D, E$ như hình vẽ dưới đây. Người ta đã xây sẵn một cây cầu nối hai đảo $A$ và $B$ (biểu thị bởi đoạn thẳng $AB$ dài $%s\\text{ km}$).\\\\\n%s\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Hỏi phải xây thêm ít nhất bao nhiêu cây cầu nữa để có thể đi lại giữa $5$ hòn đảo đó qua các cây cầu (mỗi cây cầu chỉ nối trực tiếp hai đảo với nhau)? Nêu phương án xây theo các nét đứt trên hình vẽ.\n'
        '\\item Biết độ dài các cây cầu dự kiến xây thêm là $BC = %s\\text{ km}$, $CD = %s\\text{ km}$ và $DE = %s\\text{ km}$. Tính tổng chiều dài các cây cầu cần xây thêm và tổng chiều dài cả hệ thống cầu nối $5$ đảo theo phương án đó.\n'
        '\\end{enumEX}'
    ) % (_fmt_dec(ab_d), tikz, _fmt_dec(bc_d), _fmt_dec(cd_d), _fmt_dec(de_d))
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Để nối thông $5$ hòn đảo với số cầu ít nhất, ta cần nối liên tiếp không khép kín thành một dãy gồm $5 - 1 = 4$ cây cầu.\\\\\n'
        'Vì đã có sẵn $1$ cây cầu $AB$, nên cần xây thêm ít nhất $4 - 1 = 3$ (cây cầu).\\\\\n'
        'Theo nét đứt trên hình vẽ, ta xây thêm $3$ cây cầu là $BC, CD$ và $DE$ (khi đó đi được theo chuỗi $A - B - C - D - E$).\n'
        '\\item Tổng chiều dài các cây cầu xây thêm là: $BC + CD + DE = %s + %s + %s = %s\\text{ (km)}$.\\\\\n'
        'Tổng chiều dài cả hệ thống $4$ cây cầu là: $AB + (BC + CD + DE) = %s + %s = %s\\text{ (km)}$.\n'
        '\\end{enumEX}'
    ) % (_fmt_dec(bc_d), _fmt_dec(cd_d), _fmt_dec(de_d), _fmt_dec(add_len), _fmt_dec(ab_d), _fmt_dec(add_len), _fmt_dec(tot_len))
    return _p4_wrap(noidungcauhoi, loigiai)
