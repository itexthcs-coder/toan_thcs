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


def bt_dang16_p3_b4_c8_hh6(self):
    # Real-world 1: Bap benh bi cat bot hai dau khac nhau -> trung diem dich chuyen bao nhieu cm
    L = random.choice([240, 280, 320, 360])
    c2 = random.choice([10, 12, 16, 20])
    diff = random.choice([8, 10, 12, 16, 20, 24, 30])
    c1 = c2 + diff
    half_L = L // 2
    rem = L - c1 - c2
    half_rem = rem // 2
    shift = diff // 2
    kq_str = str(shift)
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (A) at (0,0.8);\n'
        '\\coordinate (M) at (3,0.8);\n'
        '\\coordinate (B) at (6,0.8);\n'
        '\\draw[line width=1.4pt] (A)--(B);\n'
        '\\draw[line width=1pt] (2.6,0)--(3.4,0)--(3,0.8)--cycle;\n'
        '\\draw[line width=1pt] (-0.3,0)--(6.3,0);\n'
        '\\fill (A) circle (1.2pt) node[above] {$A$};\n'
        '\\fill (M) circle (1.2pt) node[above] {$M$};\n'
        '\\fill (B) circle (1.2pt) node[above] {$B$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )
    noidungcauhoi = ('Một thanh gỗ thẳng $AB$ dài $%d\\text{ cm}$ được đặt thăng bằng trên trục đỡ tại trung điểm $M$ để làm bập bênh (như hình vẽ).\\\n%sBác thợ mộc cưa bỏ $%d\\text{ cm}$ ở đầu $A$ và cưa bỏ $%d\\text{ cm}$ ở đầu $B$. Hỏi trục đỡ mới tại trung điểm $M\'$ của phần thanh gỗ còn lại phải dịch chuyển cách vị trí cũ $M$ một khoảng bằng bao nhiêu xăng-ti-mét?' % (L, tikz, c1, c2))
    loigiai = ('Ban đầu $M$ là trung điểm $AB$ nên $MA = \\dfrac{%d}{2} = %d\\text{ (cm)}$.\\\nPhần thanh gỗ còn lại $A\'B\'$ có độ dài: $%d - %d - %d = %d\\text{ (cm)}$.\\\nTrung điểm mới $M\'$ của đoạn $A\'B\'$ cách đầu $A\'$ một khoảng: $M\'A\' = \\dfrac{%d}{2} = %d\\text{ (cm)}$.\\\nKhoảng cách từ đầu $A$ ban đầu đến $M\'$ là: $AM\' = AA\' + A\'M\' = %d + %d = %d\\text{ (cm)}$.\\\nVậy khoảng cách giữa vị trí mới $M\'$ và vị trí cũ $M$ là: $MM\' = %d - %d = %d\\text{ (cm)}$.' % (L, half_L, L, c1, c2, rem, rem, half_rem, c1, half_rem, c1 + half_rem, c1 + half_rem, half_L, shift))
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)
