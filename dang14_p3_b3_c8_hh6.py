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
def bt_dang14_p3_b3_c8_hh6(self):
    parts = random.choice([4, 5, 6, 8])
    step_10 = random.choice([6, 8, 12, 15]) if parts <= 6 else random.choice([6, 8, 11])
    ab_d = Decimal(str(parts * step_10)) / Decimal('10')
    step_d = Decimal(str(step_10)) / Decimal('10')
    k = parts - 1
    p = random.randint(1, k - 2)
    q = random.randint(p + 1, k)
    dist_d = Decimal(str(q - p)) * step_d
    kq_str = _fmt_dec(dist_d)
    noidungcauhoi = (
        'Cho đoạn thẳng $AB$ dài $%s\\text{ cm}$. Trên đoạn thẳng $AB$, lấy $%d$ điểm phân biệt $M_1, M_2, \\dots, M_{%d}$ xếp theo thứ tự từ $A$ đến $B$ '
        'sao cho các điểm này chia đoạn thẳng $AB$ thành $%d$ đoạn thẳng liên tiếp có độ dài bằng nhau ($AM_1 = M_1M_2 = \\dots = M_{%d}B$). '
        'Tính độ dài đoạn thẳng $M_{%d}M_{%d}$ (đơn vị: $\\text{cm}$).'
    ) % (_fmt_dec(ab_d), k, k, parts, k, p, q)
    loigiai = (
        'Vì $%d$ điểm chia đoạn thẳng $AB$ thành $%d$ đoạn nhỏ bằng nhau nên độ dài mỗi đoạn nhỏ là: $\\dfrac{%s}{%d} = %s\\text{ (cm)}$.\\\\\n'
        'Từ điểm $M_{%d}$ đến điểm $M_{%d}$ gồm $%d - %d = %d$ đoạn nhỏ liên tiếp.\\\\\n'
        'Vậy độ dài đoạn thẳng $M_{%d}M_{%d}$ là: $%d \\cdot %s = %s\\text{ (cm)}$.'
    ) % (k, parts, _fmt_dec(ab_d), parts, _fmt_dec(step_d), p, q, q, p, q - p, p, q, q - p, _fmt_dec(step_d), kq_str)
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)
