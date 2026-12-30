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
def bt_dang15_p3_b6_c9_ds6(self):
    while True:
        n_valid = random.choice([40, 50, 80, 100])
        c5 = random.randint(5, 15)
        n_tot = n_valid + c5
        c1 = random.randint(5, n_valid // 3)
        c2 = random.randint(5, n_valid // 3)
        c3 = random.randint(5, n_valid // 3)
        c4 = n_valid - (c1 + c2 + c3)
        if c4 >= 5:
            k_even = c2 + c4
            dec = Decimal(k_even) / Decimal(n_valid)
            kq_str = _fmt_dec(dec)
            sd = format(dec.normalize(), 'f')
            if ('.' not in sd or len(sd.split('.')[1]) <= 2) and len(kq_str) <= 4:
                break
    tbl = (
        '\\begin{center}\n'
        '\\begin{tabular}{|l|c|c|c|c|c|}\n'
        '\\hline\nGiá trị thẻ & $1$ & $2$ & $3$ & $4$ & $5$ \\\\\n\\hline\nSố lần & $%d$ & $%d$ & $%d$ & $%d$ & $%d$ \\\\\n\\hline\n\\end{tabular}\n\\end{center}'
    ) % (c1, c2, c3, c4, c5)
    noidungcauhoi = (
        'Bảng sau thống kê kết quả $%d$ lần rút thẻ có hoàn lại từ hộp chứa các thẻ ghi số $1; 2; 3; 4; 5$:\\\\\n%s\n'
        'Sau khi kiểm tra, người ta phát hiện thẻ số $5$ bị lỗi nên loại bỏ toàn bộ $%d$ lượt rút được thẻ số $5$ khỏi thống kê. '
        'Trên các lượt hợp lệ còn lại, xác suất thực nghiệm của sự kiện “Rút được thẻ ghi số chẵn” bằng bao nhiêu (viết dạng số thập phân)?'
    ) % (n_tot, tbl, c5)
    loigiai = (
        'Số lượt rút hợp lệ còn lại là: $%d - %d = %d$ (lượt).\\\\\n'
        'Số lượt rút được thẻ ghi số chẵn (số $2$ hoặc số $4$) là: $%d + %d = %d$ (lượt).\\\\\n'
        'Xác suất thực nghiệm mới là: $\\dfrac{%d}{%d} = %s$.'
    ) % (n_tot, c5, n_valid, c2, c4, k_even, k_even, n_valid, kq_str)
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)
