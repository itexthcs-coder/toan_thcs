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


def bt_dang20_p3_b6_c8_hh6(self):
    # Xoe thanh goc bet 180 gom (m+1) nan tao m khe bang nhau.
    # m in {8, 12, 15, 16, 18, 24}:
    # m=8 -> 22,5 (4 chars); m=12 -> 15; m=15 -> 12; m=18 -> 10; m=24 -> 7,5 (3 chars)
    m, step_dec, k = random.choice([
        (24, Decimal('7.5'), 1),
        (40, Decimal('4.5'), 1),
        (12, Decimal('15'), random.choice([2, 3, 4, 5])),
        (15, Decimal('12'), random.choice([2, 3, 4, 5])),
        (18, Decimal('10'), random.choice([3, 4, 5, 7])),
        (20, Decimal('9'), random.choice([2, 3, 4, 5])),
    ])
    ans_dec = step_dec * k
    kq_str = _fmt_dec(ans_dec)
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (O) at (0,0);\n'
        '\\draw[line width=1pt] (2.4,0) arc (0:180:2.4) -- cycle;\n'
        '\\foreach \\a in {30,60,90,120,150} {\\draw[line width=1pt] (O)--(\\a:2.4);}\n'
        '\\fill (O) circle (1pt) node[below] {$O$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    )
    noidungcauhoi = ('Một chiếc quạt giấy khi mở hết cỡ thì hai nan ngoài cùng tạo thành một góc bẹt ($180^\\circ$) và các nan quạt chia góc bẹt đó thành $%d$ góc nhỏ bằng nhau (hình vẽ chỉ mang tính minh họa). Hỏi góc tạo bởi hai nan cách nhau đúng $%d$ khoảng khe liên tiếp có số đo bằng bao nhiêu độ? (Nếu là số thập phân thì dùng dấu phẩy).\\\\\n%s' % (m, k, tikz))
    loigiai = ('Mỗi khe giữa hai nan quạt liên tiếp có góc ở tâm bằng: $180^\\circ : %d = %s^\\circ$.\\\\\nGóc tạo bởi hai nan cách nhau $%d$ khoảng khe là: $%d \\cdot %s^\\circ = %s^\\circ$.\\\\\nVậy đáp án là $%s$.' % (m, _fmt_dec(step_dec), k, k, _fmt_dec(step_dec), kq_str, kq_str))
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)
