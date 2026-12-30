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


def bt_dang5_p3_b1_c9_ds6(self):
    # Cac so lieu trong [2..9] (6 so hop li + 1 so am bat hop li). Trung binh trong [2..9] -> round 1 decimal <= 3 chars (e.g. 5,7)!
    goods = [random.randint(3, 9) for _ in range(6)]
    bad = random.choice([-2, -5, -9])
    items = goods + [bad]
    random.shuffle(items)
    avg = Decimal(sum(goods)) / Decimal(6)
    avg_r = avg.quantize(Decimal('0.1'), rounding=ROUND_HALF_UP)
    kq_str = _fmt_dec(avg_r)
    seq_txt = '; '.join('$%d$' % x for x in items)
    noidungcauhoi = ('Dãy số liệu thống kê độ dài cạnh của các đa giác (tính theo $\\text{cm}$) gồm $7$ giá trị: %s. Loại bỏ số liệu không hợp lí rồi tính trung bình cộng của $6$ số liệu hợp lí còn lại (làm tròn kết quả đến chữ số thập phân thứ nhất và dùng dấu phẩy).' % seq_txt)
    loigiai = ('Độ dài cạnh phải là số dương, nên số liệu không hợp lí là $%d$.\\\\\nTổng $6$ số liệu hợp lí còn lại là: $%s = %d$.\\\\\nTrung bình cộng của $6$ số liệu đó là: $\\dfrac{%d}{6} \\approx %s$. Vậy đáp án là $%s$.' % (bad, ' + '.join(str(x) for x in goods), sum(goods), sum(goods), kq_str, kq_str))
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)
