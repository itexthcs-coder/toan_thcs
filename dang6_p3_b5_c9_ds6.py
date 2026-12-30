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
def bt_dang6_p3_b5_c9_ds6(self):
    while True:
        a, b, c = random.choice([(1, 3, 5), (2, 4, 7), (1, 4, 6), (2, 5, 9), (3, 5, 8)])
        N = random.randint(12, 18)
        ka = random.randint(3, 6)
        kc = random.randint(2, N - ka - 2)
        kb = N - ka - kc
        T = a * ka + b * kb + c * kc
        if kb >= 2 and kc >= 2 and T <= 150:
            break
    rem = N - ka
    rem_T = T - a * ka
    noidungcauhoi = (
        'Trong một hộp kín có ba loại tấm thẻ ghi các số $%d$; $%d$ và $%d$. '
        'An rút ngẫu nhiên $1$ thẻ, ghi lại số rồi trả lại hộp; thực hiện liên tiếp $%d$ lần thì thu được tổng các số đã ghi bằng $%d$. '
        'Biết rằng sự kiện “Rút được thẻ ghi số $%d$” xảy ra đúng $%d$ lần. '
        'Hỏi sự kiện “Rút được thẻ ghi số $%d$” đã xảy ra bao nhiêu lần?'
    ) % (a, b, c, N, T, a, ka, c)
    loigiai = (
        'Sau $%d$ lần rút thẻ số $%d$, còn lại $%d - %d = %d$ lần rút chỉ gồm hai loại thẻ $%d$ và $%d$.\\\\\n'
        'Tổng số điểm của $%d$ lần rút còn lại là: $%d - %d \\cdot %d = %d$.\\\\\n'
        'Nếu cả $%d$ lần đều là thẻ $%d$ thì tổng là $%d \\cdot %d = %d$.\\\\\n'
        'Mỗi lần thay thẻ $%d$ bằng thẻ $%d$ làm tổng tăng thêm $%d - %d = %d$.\\\\\n'
        'Vậy số lần rút được thẻ ghi số $%d$ là: $(%d - %d) : %d = %d$ (lần).'
    ) % (
        ka, a, N, ka, rem, b, c,
        rem, T, a, ka, rem_T,
        rem, b, b, rem, b * rem,
        b, c, c, b, c - b,
        c, rem_T, b * rem, c - b, kc
    )
    return _p3_wrap(noidungcauhoi, str(kc), loigiai)
