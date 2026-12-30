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
def bt_dang19_p3_b3_c8_hh6(self):
    d1_10 = random.choice([12, 15, 18, 22])
    d2_10 = random.choice([20, 24, 25, 28])
    d3_10 = random.choice([6, 8, 12])
    tot_10 = d1_10 + 2 * d2_10 - d3_10
    d1_d = Decimal(str(d1_10)) / Decimal('10')
    d2_d = Decimal(str(d2_10)) / Decimal('10')
    d3_d = Decimal(str(d3_10)) / Decimal('10')
    ab_d = d1_d + d2_d
    bm_d = d2_d - d3_d
    tot_d = Decimal(str(tot_10)) / Decimal('10')
    kq_str = _fmt_dec(tot_d)
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (0.8,0);\n'
        '\\coordinate (O) at (2.4,0);\n'
        '\\coordinate (M) at (3.5,0);\n'
        '\\coordinate (B) at (5.0,0);\n'
        '\\draw[line width=1pt] (0,0)--(5.8,0);\n'
        '\\fill (A) circle (1.2pt) node[below] {$A$};\n'
        '\\fill (O) circle (1.2pt) node[below] {$O$};\n'
        '\\fill (M) circle (1.2pt) node[below] {$M$};\n'
        '\\fill (B) circle (1.2pt) node[below] {$B$};\n'
        '\\node[left] at (0,0) {$x$};\n'
        '\\node[right] at (5.8,0) {$y$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )
    noidungcauhoi = (
        'Dọc theo một con đường thẳng $xy$ đi qua trạm kiểm lâm $O$, trạm gác $A$ đặt trên tia $Ox$ cách $O$ một khoảng $%s\\text{ km}$, trạm gác $B$ đặt trên tia $Oy$ cách $O$ một khoảng $%s\\text{ km}$. '
        'Một nhân viên đi xe máy tuần tra xuất phát từ $A$ chạy thẳng qua $O$ tới $B$, sau đó quay lại dừng tại chốt $M$ nằm giữa $O$ và $B$ cách $O$ một khoảng $%s\\text{ km}$ (như hình vẽ). '
        'Tính tổng quãng đường nhân viên đó đã đi (đơn vị: $\\text{km}$).\\\\\n%s'
    ) % (_fmt_dec(d1_d), _fmt_dec(d2_d), _fmt_dec(d3_d), tikz)
    loigiai = (
        '- Vì $A \\in Ox$ ($A \\ne O$) và $B \\in Oy$ ($B \\ne O$) nên $O$ nằm giữa $A$ và $B$, suy ra $AB = OA + OB = %s + %s = %s\\text{ (km)}$.\\\\\n'
        '- Vì chốt $M$ nằm giữa $O$ và $B$ nên quãng đường quay lại từ $B$ về $M$ là: $BM = OB - OM = %s - %s = %s\\text{ (km)}$.\\\\\n'
        'Vậy tổng quãng đường nhân viên đã đi là: $AB + BM = %s + %s = %s\\text{ (km)}$.'
    ) % (_fmt_dec(d1_d), _fmt_dec(d2_d), _fmt_dec(ab_d), _fmt_dec(d2_d), _fmt_dec(d3_d), _fmt_dec(bm_d), _fmt_dec(ab_d), _fmt_dec(bm_d), kq_str)
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)
