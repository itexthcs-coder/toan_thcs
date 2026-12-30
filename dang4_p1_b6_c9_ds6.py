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


def _p1_wrap(noidungcauhoi, da, ds, loigiai):
    seen = {da}
    unique_ds = []
    for d in ds:
        if d not in seen:
            seen.add(d)
            unique_ds.append(d)
    assert len(unique_ds) == 3, 'Need 3 distinct distractors, got ' + str(unique_ds)
    opts = ['\\True ' + str(da), str(unique_ds[0]), str(unique_ds[1]), str(unique_ds[2])]
    random.shuffle(opts)
    dapan = '\\choice \n{' + opts[0] + '}\n{' + opts[1] + '}\n{' + opts[2] + '}\n{' + opts[3] + '}\n'
    return ('\\begin{minipage}{\\textwidth} \n' +
            '\\begin{ex}\n' +
            str(noidungcauhoi) + '\n' + str(dapan) +
            '\\loigiai{ \n' + str(loigiai) + '}\n' +
            '\\end{ex}\n \\end{minipage} \n\n')
def bt_dang4_p1_b6_c9_ds6(self):
    n1 = random.choice([40, 50, 60])
    k1 = random.randint(int(0.4 * n1), int(0.7 * n1))
    n2 = random.choice([80, 100, 120])
    k2 = random.randint(int(0.4 * n2), int(0.7 * n2))
    while Fraction(k1, n1) == Fraction(k2, n2):
        k2 += 1
    da = 'Cả hai bạn An và Bình đều nói đúng vì mỗi bạn thực hiện số lần tung khác nhau'
    ds = [
        'Chỉ bạn Bình đúng vì bạn Bình gieo nhiều lần hơn',
        'Chỉ bạn An đúng vì xác suất thực nghiệm luôn không đổi',
        'Cả hai bạn đều sai vì xác suất phải bằng $\\dfrac{1}{2}$',
    ]
    noidungcauhoi = (
        'An gieo một đồng xu cân đối $%d$ lần và thấy có $%d$ lần xuất hiện mặt Sấp. '
        'Bình lấy đồng xu đó gieo $%d$ lần và thấy có $%d$ lần xuất hiện mặt Sấp. '
        'An kết luận xác suất thực nghiệm của sự kiện mặt Sấp xuất hiện là $\\dfrac{%d}{%d}$, còn Bình kết luận là $\\dfrac{%d}{%d}$. Nhận xét nào sau đây đúng?'
    ) % (n1, k1, n2, k2, k1, n1, k2, n2)
    loigiai = (
        'Xác suất thực nghiệm phụ thuộc vào người thực hiện và số lần thực hiện thí nghiệm. '
        'Theo kết quả của từng bạn, xác suất thực nghiệm của An là $\\dfrac{%d}{%d}$ và của Bình là $\\dfrac{%d}{%d}$, nên cả hai bạn đều nói đúng.'
    ) % (k1, n1, k2, n2)
    return _p1_wrap(noidungcauhoi, da, ds, loigiai)
