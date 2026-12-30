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


def _p3_wrap(noidungcauhoi, kq_str, loigiai):
    assert 1 <= len(kq_str) <= 4, 'Answer exceeds 4 chars: ' + str(kq_str)
    dapan = '\\shortans[0]{$%s$}\n' % kq_str
    return ('\\begin{minipage}{\\textwidth} \n' +
            '\\begin{ex}\n' +
            str(noidungcauhoi) + '\n' + str(dapan) +
            '\\loigiai{ \n' + str(loigiai) + '}\n' +
            '\\end{ex}\n \\end{minipage} \n\n')


def bt_dang19_p3_b6_c8_hh6(self):
    # Tong 3 goc = 180. Cho goc dinh BAC = k lan goc doc B (voi C = B).
    # BAC = k*B => (k+2)*B = 180. Chon k in {2, 3, 4, 6, 7, 10}:
    # k=2 -> B=45, A=90; k=3 -> B=36, A=108; k=4 -> B=30, A=120; k=6 -> B=22,5, A=135; k=7 -> B=20, A=140; k=10 -> B=15, A=150
    k, ang_b, ang_a = random.choice([
        (3, Decimal('36'), Decimal('108')),
        (4, Decimal('30'), Decimal('120')),
        (7, Decimal('20'), Decimal('140')),
        (10, Decimal('15'), Decimal('150')),
        (13, Decimal('12'), Decimal('156')),
    ])
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (B) at (0,0);\n'
        '\\coordinate (C) at (4.0,0);\n'
        '\\coordinate (A) at (2.0,1.2);\n'
        '\\draw[line width=1pt] (B)--(A)--(C);\n'
        '\\draw[line width=1pt, dashed] (B)--(C);\n'
        '\\fill (A) circle (1pt) node[above] {$A$};\n'
        '\\fill (B) circle (1pt) node[left] {$B$};\n'
        '\\fill (C) circle (1pt) node[right] {$C$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )
    ask = random.choice(['base', 'top'])
    if ask == 'base':
        kq_str = _fmt_dec(ang_b)
        ask_txt = 'góc dốc $\\widehat{ABC}$ có số đo bằng bao nhiêu độ'
        end_txt = 'Vậy góc dốc $\\widehat{ABC} = %s^\\circ$ (đáp án: $%s$).' % (kq_str, kq_str)
    else:
        kq_str = _fmt_dec(ang_a)
        ask_txt = 'góc đỉnh nóc $\\widehat{BAC}$ có số đo bằng bao nhiêu độ'
        end_txt = 'Vậy $\\widehat{BAC} = %d \\cdot %s^\\circ = %s^\\circ$ (đáp án: $%s$).' % (k, _fmt_dec(ang_b), kq_str, kq_str)
    noidungcauhoi = ('Mặt cắt một mái nhà chữ $A$ có dạng tam giác $ABC$ cân đối như hình vẽ, trong đó hai góc dốc bằng nhau ($\\widehat{ABC} = \\widehat{ACB}$), góc ở đỉnh nóc $\\widehat{BAC}$ gấp $%d$ lần góc dốc $\\widehat{ABC}$ và tổng số đo ba góc của tam giác bằng $180^\\circ$. Hỏi %s? (Nếu là số thập phân thì dùng dấu phẩy).\\\\\n%s' % (k, ask_txt, tikz))
    loigiai = ('Vì $\\widehat{ABC} = \\widehat{ACB}$ và $\\widehat{BAC} = %d \\cdot \\widehat{ABC}$ nên tổng ba góc tương ứng với $%d + 1 + 1 = %d$ lần góc $\\widehat{ABC}$.\\\\\nDo tổng ba góc bằng $180^\\circ$ nên $\\widehat{ABC} = 180^\\circ : %d = %s^\\circ$.\\\\\n%s' % (k, k, k + 2, k + 2, _fmt_dec(ang_b), end_txt))
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)
