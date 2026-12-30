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
def bt_dang20_p3_b3_c8_hh6(self):
    w_10 = random.choice([11, 12, 13, 14])
    diff_10 = random.choice([6, 8, 10])
    l_10 = w_10 + diff_10
    gap_10 = random.choice([4, 5, 6, 8])
    tot_10 = 2 * (w_10 + l_10) - gap_10
    w_d = Decimal(str(w_10)) / Decimal('10')
    diff_d = Decimal(str(diff_10)) / Decimal('10')
    l_d = Decimal(str(l_10)) / Decimal('10')
    gap_d = Decimal(str(gap_10)) / Decimal('10')
    perim_d = Decimal('2') * (w_d + l_d)
    tot_d = Decimal(str(tot_10)) / Decimal('10')
    kq_str = _fmt_dec(tot_d)
    noidungcauhoi = (
        'Một tấm bảng lớp học hình chữ nhật có chiều rộng bằng $%s\\text{ m}$ và chiều dài hơn chiều rộng là $%s\\text{ m}$. '
        'Cô giáo dùng dải băng trang trí dán viền dọc theo bốn cạnh xung quanh mép bảng nhưng chừa lại một đoạn thẳng ở mép dưới dài $%s\\text{ m}$ để gắn khay đựng phấn. '
        'Tính tổng chiều dài dải băng trang trí đã dùng (đơn vị: $\\text{m}$).'
    ) % (_fmt_dec(w_d), _fmt_dec(diff_d), _fmt_dec(gap_d))
    loigiai = (
        'Chiều dài của tấm bảng là: $%s + %s = %s\\text{ (m)}$.\\\\\n'
        'Tổng chiều dài bốn cạnh xung quanh mép bảng là: $2 \\cdot (%s + %s) = %s\\text{ (m)}$.\\\\\n'
        'Vì chừa lại một đoạn dài $%s\\text{ m}$ ở mép dưới nên chiều dài dải băng trang trí cần dùng là: $%s - %s = %s\\text{ (m)}$.'
    ) % (_fmt_dec(w_d), _fmt_dec(diff_d), _fmt_dec(l_d), _fmt_dec(w_d), _fmt_dec(l_d), _fmt_dec(perim_d), _fmt_dec(gap_d), _fmt_dec(perim_d), _fmt_dec(gap_d), kq_str)
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)
