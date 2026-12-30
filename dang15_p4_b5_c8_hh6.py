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


def _p4_wrap(noidungcauhoi, loigiai):
    return ('\\begin{minipage}{\\textwidth} \n' +
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n' +
            '\\end{ex}\n \\end{minipage} \n\n')


def bt_dang15_p4_b5_c8_hh6(self):
    v = random.choice(['O', 'M', 'A'])
    # Choose non-triangular number M in {12, 16, 20, 24}
    M, n_next, c_next = random.choice([(12, 6, 15), (16, 7, 21), (20, 7, 21), (24, 8, 28)])
    add_need = c_next - M
    noidungcauhoi = (
        'Một học sinh dự đoán rằng với $n$ tia phân biệt chung gốc $%s$ ($n \\ge 2$, không có hai tia nào đối nhau), tổng số góc đỉnh $%s$ tạo thành bằng đúng $%d$ góc.\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Hãy giải thích vì sao dự đoán trên là sai (không tồn tại số tự nhiên $n$ nào để số góc bằng $%d$).\n'
        '\\item Tìm số góc $M\\prime$ nhỏ nhất lớn hơn $%d$ sao cho tồn tại số tia $n$ tương ứng, và xác định số tia $n$ đó.\n'
        '\\end{enumEX}'
    ) % (v, v, M, M, M)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Giả sử có $n$ tia chung gốc $%s$ tạo thành $%d$ góc, khi đó $\\dfrac{n(n - 1)}{2} = %d \\Rightarrow n(n - 1) = %d$.\\\\\n'
        'Mà tích của hai số tự nhiên liên tiếp gần $%d$ là: $%d \\cdot %d = %d < %d < %d = %d \\cdot %d$.\\\\\n'
        'Vì giữa hai tích liên tiếp đó không có số tự nhiên $n$ nào nên không thể tạo được đúng $%d$ góc.\n'
        '\\item Tích của hai số tự nhiên liên tiếp nhỏ nhất lớn hơn $%d$ là $%d \\cdot %d = %d$, ứng với $n = %d$ tia.\\\\\n'
        'Vậy số góc nhỏ nhất lớn hơn $%d$ có thể tạo thành là $M\\prime = %d$ góc (khi đó $n = %d$ tia, tăng thêm $%d$ góc so với $%d$).\n'
        '\\end{enumEX}'
    ) % (v, M, M, 2 * M, 2 * M, n_next - 1, n_next - 2, (n_next - 1) * (n_next - 2), 2 * M, 2 * c_next, n_next, n_next - 1, M, 2 * M, n_next, n_next - 1, 2 * c_next, n_next, M, c_next, n_next, add_need, M)
    return _p4_wrap(noidungcauhoi, loigiai)
