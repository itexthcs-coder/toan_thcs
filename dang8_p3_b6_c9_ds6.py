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
def bt_dang8_p3_b6_c9_ds6(self):
    while True:
        n1 = random.choice([20, 25, 40])
        p1 = random.choice([20, 25, 40, 50, 60, 75, 80])
        if (n1 * p1) % 100 != 0:
            continue
        k1 = (n1 * p1) // 100
        n2 = random.choice([20, 30, 40])
        k2 = random.randint(5, n2 - 5)
        n3 = random.choice([20, 30, 40, 50])
        non_k3 = random.randint(4, n3 - 4)
        k3 = n3 - non_k3
        n_tot = n1 + n2 + n3
        k_tot = k1 + k2 + k3
        if n_tot in (80, 100, 125):
            dec = Decimal(k_tot) / Decimal(n_tot)
            kq_str = _fmt_dec(dec)
            sd = format(dec.normalize(), 'f')
            if ('.' not in sd or len(sd.split('.')[1]) <= 2) and len(kq_str) <= 4:
                break
    noidungcauhoi = (
        'Một thí nghiệm khảo sát sự kiện $E$ được thực hiện qua $3$ đợt:\\\\\n'
        '- Đợt $1$: thực hiện $%d$ lần, xác suất thực nghiệm của $E$ là $%d\\%%$.\\\\\n'
        '- Đợt $2$: thực hiện $%d$ lần, sự kiện $E$ xảy ra $%d$ lần.\\\\\n'
        '- Đợt $3$: thực hiện $%d$ lần, có $%d$ lần sự kiện $E$ \\textbf{không} xảy ra.\\\\\n'
        'Tính xác suất thực nghiệm chung của sự kiện $E$ trên cả $3$ đợt (viết dạng số thập phân).'
    ) % (n1, p1, n2, k2, n3, non_k3)
    loigiai = (
        '- Số lần $E$ xảy ra ở đợt $1$ là: $%d \\cdot %d\\%% = %d$.\\\\\n'
        '- Số lần $E$ xảy ra ở đợt $2$ là: $%d$.\\\\\n'
        '- Số lần $E$ xảy ra ở đợt $3$ là: $%d - %d = %d$.\\\\\n'
        'Tổng số lần $E$ xảy ra là $%d + %d + %d = %d$ trên tổng $%d + %d + %d = %d$ lần thử.\\\\\n'
        'Xác suất thực nghiệm chung là: $\\dfrac{%d}{%d} = %s$.'
    ) % (n1, p1, k1, k2, n3, non_k3, k3, k1, k2, k3, k_tot, n1, n2, n3, n_tot, k_tot, n_tot, kq_str)
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)
