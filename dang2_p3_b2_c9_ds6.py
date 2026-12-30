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


def bt_dang2_p3_b2_c9_ds6(self):
    b1 = random.choice([10, 15, 20])
    b2 = b1 + 10
    b3 = b2 + 10
    raw = random.sample(range(b1, b3 + 12), 12)
    mid = [v for v in raw if b2 <= v < b3]
    while len(mid) < 3 or sum(mid) > 999:
        raw = random.sample(range(b1, b3 + 12), 12)
        mid = [v for v in raw if b2 <= v < b3]
    ans = sum(mid)
    kq_str = str(ans)
    raw_txt = '; '.join('$%d$' % v for v in raw)
    noidungcauhoi = 'Cho dãy gồm $12$ số tự nhiên:\\\\\n%s.\\\\\nKhi phân loại các số trên vào bảng thống kê gồm ba nhóm: từ $%d$ đến dưới $%d$ (Nhóm $I$), từ $%d$ đến dưới $%d$ (Nhóm $II$), từ $%d$ trở lên (Nhóm $III$), hãy tính tổng tất cả các số thuộc Nhóm $II$.' % (raw_txt, b1, b2, b2, b3, b3)
    loigiai = 'Các số thuộc Nhóm $II$ (từ $%d$ đến dưới $%d$) gồm: $%s$.\\\\\nTổng các số thuộc Nhóm $II$ là: $%s = %d$. Vậy đáp án là $%d$.' % (b2, b3, ', '.join(str(x) for x in mid), ' + '.join(str(x) for x in mid), ans, ans)
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)
