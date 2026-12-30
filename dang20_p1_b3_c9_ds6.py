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
    assert len(unique_ds) == 3, 'Expected 3 distinct distractors'
    list_1 = ['\\True ' + da] + unique_ds
    random.shuffle(list_1)
    return ('\\begin{minipage}{\\textwidth} \n' +
            '\\begin{ex}\n' +
            str(noidungcauhoi) + '\n\\choice \n' +
            '{' + str(list_1[0]) + '}\n' +
            '{' + str(list_1[1]) + '}\n' +
            '{' + str(list_1[2]) + '}\n' +
            '{' + str(list_1[3]) + '}\n' +
            '\\loigiai{' + str(loigiai) + '}\n' +
            '\\end{ex}\n \\end{minipage} \n\n')


def bt_dang20_p1_b3_c9_ds6(self):
    step = random.choice([5, 10, 20, 25])
    k = random.randint(4, 7)
    val = step * k
    mode = random.choice([1, 2])
    if mode == 1:
        noidungcauhoi = 'Khi vẽ biểu đồ cột có trục đứng chia vạch đều nhau, mỗi khoảng giữa hai vạch liên tiếp ứng với $%d$ đơn vị. Để biểu diễn số liệu $%d$, đỉnh cột nằm ở vạch chia thứ mấy (không kể vạch $0$)?' % (step, val)
        da = 'Vạch thứ $%d$' % k
        ds = ['Vạch thứ $%d$' % (k + 1), 'Vạch thứ $%d$' % (k - 1), 'Vạch thứ $%d$' % (k + 2)]
        loigiai = 'Vì mỗi khoảng chia ứng với $%d$ đơn vị nên số $%d$ ứng với vạch thứ $%d : %d = %d$ (kể từ trên vạch $0$).' % (step, val, val, step, k)
    else:
        max_v = step * k
        noidungcauhoi = 'Một bảng thống kê có các số liệu đều là bội của $%d$, trong đó giá trị lớn nhất là $%d$. Nếu chọn bước chia trục đứng là $%d$ đơn vị mỗi vạch (bắt đầu từ $0$), cần ít nhất bao nhiêu vạch chia lớn hơn $0$ để chứa hết các cột?' % (step, max_v, step)
        da = '$%d$ vạch' % k
        ds = ['$%d$ vạch' % (k - 1), '$%d$ vạch' % (k + 2), '$%d$ vạch' % (k + 3)]
        loigiai = 'Vì $%d : %d = %d$ nên cần tối thiểu $%d$ vạch chia phía trên $0$ để biểu diễn được cột cao nhất.' % (max_v, step, k, k)
    return _p1_wrap(noidungcauhoi, da, ds, loigiai)
