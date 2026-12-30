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


def bt_dang7_p3_b4_c8_hh6(self):
    pts = random.sample(['A', 'B', 'M', 'P', 'Q'], 5)
    pA, pP, pM, pQ, pB = pts
    x_len = random.choice([2, 3, 4, 5, 6, 7, 8, 9])
    ab = 4 * x_len
    total_sum = 20 * x_len
    kq_str = str(total_sum)
    noidungcauhoi = ('Cho đoạn thẳng $%s%s = %d\\text{ cm}$. Gọi $%s$ là trung điểm của đoạn thẳng $%s%s$; $%s$ và $%s$ lần lượt là trung điểm của các đoạn thẳng $%s%s$ và $%s%s$. Tính tổng độ dài của tất cả các đoạn thẳng có hai đầu mút là hai trong năm điểm $%s, %s, %s, %s, %s$ (đơn vị: $\\text{cm}$).' % (pA, pB, ab, pM, pA, pB, pP, pQ, pA, pM, pM, pB, pA, pP, pM, pQ, pB))
    loigiai = ('Vì $%s$ là trung điểm $%s%s$ nên $%s%s = %s%s = %d\\text{ cm}$; tiếp tục lấy trung điểm $%s, %s$ ta được $%s%s = %s%s = %s%s = %s%s = %d\\text{ cm}$.\\\\\nTrong $10$ đoạn thẳng tạo bởi $5$ điểm $%s, %s, %s, %s, %s$ gồm:\\\\\n- $4$ đoạn dài $%d\\text{ cm}$ ($%s%s, %s%s, %s%s, %s%s$), tổng bằng $%d\\text{ cm}$;\\\\\n- $3$ đoạn dài $%d\\text{ cm}$ ($%s%s, %s%s, %s%s$), tổng bằng $%d\\text{ cm}$;\\\\\n- $2$ đoạn dài $%d\\text{ cm}$ ($%s%s, %s%s$), tổng bằng $%d\\text{ cm}$;\\\\\n- $1$ đoạn dài $%d\\text{ cm}$ ($%s%s$).\\\\\nVậy tổng độ dài cần tìm là: $%d + %d + %d + %d = %d\\text{ (cm)}$.' % (pM, pA, pB, pA, pM, pM, pB, 2 * x_len, pP, pQ, pA, pP, pP, pM, pM, pQ, pQ, pB, x_len, pA, pP, pM, pQ, pB, x_len, pA, pP, pP, pM, pM, pQ, pQ, pB, 4 * x_len, 2 * x_len, pA, pM, pP, pQ, pM, pB, 6 * x_len, 3 * x_len, pA, pQ, pP, pB, 6 * x_len, ab, pA, pB, 4 * x_len, 6 * x_len, 6 * x_len, ab, total_sum))
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)
