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


def bt_dang1_p3_b1_c9_ds6(self):
    goods = random.sample(range(5, 25), 5)
    bad1 = random.choice([-4, -7, -2])
    bad2 = _fmt_dec(Decimal(str(random.choice(['3.5', '5.5', '7.5']))))
    all_strs = [str(g) for g in goods] + [str(bad1), bad2]
    random.shuffle(all_strs)
    ans = sum(goods)
    kq_str = str(ans)
    seq_txt = '; '.join('$%s$' % s for s in all_strs)
    noidungcauhoi = ('Cho dãy dữ liệu thống kê số phần tử của các tập hợp (mỗi tập hợp có ít nhất $1$ phần tử): %s. Sau khi loại bỏ các số liệu không hợp lí, hãy tính tổng tất cả các số liệu hợp lí còn lại.' % seq_txt)
    loigiai = ('Số phần tử của một tập hợp phải là số nguyên dương, nên hai giá trị không hợp lí là $%d$ và $%s$.\\\\\nNăm số liệu hợp lí còn lại là: %s.\\\\\nTổng của chúng bằng: $%s = %d$. Vậy đáp án là $%d$.' % (bad1, bad2, ', '.join('$%d$' % g for g in goods), ' + '.join(str(g) for g in goods), ans, ans))
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)
