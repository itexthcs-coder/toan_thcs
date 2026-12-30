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
def bt_dang12_p3_b5_c9_ds6(self):
    while True:
        n_rolls = random.choice([10, 20])
        p = random.choice([3, 4, 5])
        q = random.choice([1, 2, 3])
        rule_type = random.choice([1, 2])
        rolls = [random.randint(1, 6) for _ in range(n_rolls)]
        if rule_type == 1:
            hit_set = {2, 4, 6}
            rule_desc = 'mặt số chẵn'
        else:
            hit_set = {2, 3, 5}
            rule_desc = 'mặt số nguyên tố'
        c_hit = sum(1 for r in rolls if r in hit_set)
        c_miss = n_rolls - c_hit
        total = p * c_hit - q * c_miss
        avg_dec = Decimal(total) / Decimal(n_rolls)
        kq_str = _fmt_dec(avg_dec)
        if avg_dec != 0 and Decimal('-9.9') <= avg_dec <= Decimal('9.99') and len(kq_str) <= 4 and c_hit >= 2 and c_miss >= 2:
            break
    r_str = '; '.join(str(r) for r in rolls)
    noidungcauhoi = (
        'Thực hiện gieo một con xúc xắc cân đối $6$ mặt liên tiếp $%d$ lần, thu được dãy số chấm là:\\\\\n'
        '$%s$.\\\\\n'
        'Quy ước mỗi lần ra %s được cộng $%d$ điểm, các mặt còn lại bị trừ $%d$ điểm. '
        'Tính số điểm trung bình mỗi lần gieo (nếu là số thập phân thì viết gọn bằng dấu phẩy).'
    ) % (n_rolls, r_str, rule_desc, p, q)
    loigiai = (
        'Trong $%d$ lần gieo có $%d$ lần ra %s (được cộng $%d \\cdot %d = %d$ điểm) và $%d$ lần ra các mặt còn lại (bị trừ $%d \\cdot %d = %d$ điểm).\\\\\n'
        'Tổng số điểm sau $%d$ lần gieo là: $%d - %d = %d$ (điểm).\\\\\n'
        'Số điểm trung bình mỗi lần gieo là: $\\dfrac{%d}{%d} = %s$ (điểm).'
    ) % (n_rolls, c_hit, rule_desc, c_hit, p, p * c_hit, c_miss, c_miss, q, q * c_miss, n_rolls, p * c_hit, q * c_miss, total, total, n_rolls, kq_str)
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)
