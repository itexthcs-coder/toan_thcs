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
def bt_dang11_p3_b5_c9_ds6(self):
    p, q = random.choice([(2, 3), (3, 5), (2, 5), (3, 4), (4, 5)])
    while True:
        a = random.randint(1, 15)
        b = a + random.randint(35, 65)
        total = b - a + 1
        cp = sum(1 for n in range(a, b + 1) if n % p == 0)
        cq = sum(1 for n in range(a, b + 1) if n % q == 0)
        cpq = sum(1 for n in range(a, b + 1) if n % (p * q) == 0)
        ans = total - (cp + cq - cpq)
        if cpq >= 2 and 10 <= ans <= 99:
            break
    noidungcauhoi = (
        'Một hộp đựng các tấm thẻ được đánh số nguyên liên tiếp từ $%d$ đến $%d$. Rút ngẫu nhiên $1$ tấm thẻ từ hộp. '
        'Có bao nhiêu kết quả thuận lợi cho sự kiện: “Số ghi trên thẻ không chia hết cho $%d$ và cũng không chia hết cho $%d$”?'
    ) % (a, b, p, q)
    loigiai = (
        'Tổng số thẻ trong hộp là $%d - %d + 1 = %d$.\\\\\n'
        'Số thẻ ghi số chia hết cho $%d$ là $%d$; số thẻ chia hết cho $%d$ là $%d$; số thẻ chia hết cho cả $%d$ và $%d$ (tức chia hết cho $%d$) là $%d$.\\\\\n'
        'Số thẻ chia hết cho ít nhất một trong hai số $%d$ hoặc $%d$ là: $%d + %d - %d = %d$.\\\\\n'
        'Vậy số kết quả để số trên thẻ không chia hết cho cả $%d$ và $%d$ là: $%d - %d = %d$.'
    ) % (a, b, total, p, cp, q, cq, p, q, p * q, cpq, p, q, cp, cq, cpq, cp + cq - cpq, p, q, total, cp + cq - cpq, ans)
    return _p3_wrap(noidungcauhoi, str(ans), loigiai)
