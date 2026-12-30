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


def bt_dang15_p4_b1_c9_ds6(self):
    goods = random.sample(range(12, 28), 5)
    target_avg = random.choice([18, 20, 22])
    # Can (sum(goods) + true_val) / 6 = target_avg
    true_val = 6 * target_avg - sum(goods)
    while true_val <= 5 or true_val in goods:
        target_avg += 1
        true_val = 6 * target_avg - sum(goods)
    bad_val = random.choice([-4, -6, -9])
    all_items = goods + [bad_val]
    random.shuffle(all_items)
    noidungcauhoi = (
        'Dãy số liệu về số phần tử dương của $6$ tập hợp được ghi lại như sau: %s.\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Chỉ ra dữ liệu không hợp lí trong dãy trên và giải thích lí do.\n'
        '\\item Khi sửa lại dữ liệu không hợp lí đó thành một giá trị đúng $m$ thì trung bình cộng của cả $6$ số liệu đúng bằng $%d$. Hãy tìm $m$.\n'
        '\\end{enumEX}'
    ) % ('; '.join('$%d$' % x for x in all_items), target_avg)
    s5 = sum(goods)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Vì các tập hợp đang xét đều có số phần tử dương, nên giá trị âm $%d$ là dữ liệu không hợp lí.\n'
        '\\item Để trung bình cộng của $6$ số liệu đúng bằng $%d$, tổng của cả $6$ số liệu phải là: $6 \\cdot %d = %d$.\\\\\n'
        'Tổng $5$ số liệu hợp lí đã biết là: $%s = %d$.\\\\\n'
        'Vậy giá trị đúng $m$ cần tìm là: $m = %d - %d = %d$.\n'
        '\\end{enumEX}'
    ) % (bad_val, target_avg, target_avg, 6 * target_avg, ' + '.join(str(x) for x in goods), s5, 6 * target_avg, s5, true_val)
    return _p4_wrap(noidungcauhoi, loigiai)
