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
def bt_dang3_p1_b3_c8_hh6(self):
    pts = random.sample(['A', 'B', 'C', 'D', 'M', 'N', 'P', 'Q'], 3)
    pA, pB, pC = pts
    mode = random.choice(['sym', 'distinct'])
    if mode == 'sym':
        noidungcauhoi = ('Cho ba điểm $%s, %s, %s$ thẳng hàng sao cho điểm $%s$ nằm giữa hai điểm $%s$ và $%s$. Khẳng định nào sau đây đúng?' % (pA, pB, pC, pB, pA, pC))
        da = 'Đoạn thẳng $%s%s$ và đoạn thẳng $%s%s$ là cùng một đoạn thẳng' % (pA, pB, pB, pA)
        ds = [
            'Đoạn thẳng $%s%s$ và đoạn thẳng $%s%s$ là hai đoạn thẳng khác nhau' % (pA, pB, pB, pA),
            'Đoạn thẳng $%s%s$ và đoạn thẳng $%s%s$ trùng nhau' % (pA, pB, pA, pC),
            'Điểm $%s$ nằm trên đoạn thẳng $%s%s$' % (pC, pA, pB),
        ]
        loigiai = ('Đoạn thẳng $%s%s$ hay đoạn thẳng $%s%s$ đều gồm hai đầu mút $%s, %s$ và tất cả các điểm nằm giữa chúng nên chúng là cùng một đoạn thẳng. Hai đoạn thẳng $%s%s$ và $%s%s$ có đầu mút khác nhau nên không trùng nhau.' % (pA, pB, pB, pA, pA, pB, pA, pB, pA, pC))
    else:
        noidungcauhoi = ('Cho hai điểm phân biệt $%s$ và $%s$. Khẳng định nào sau đây \\textbf{sai}?' % (pA, pB))
        da = 'Đoạn thẳng $%s%s$ kéo dài mãi về hai phía' % (pA, pB)
        ds = [
            'Đoạn thẳng $%s%s$ còn được gọi là đoạn thẳng $%s%s$' % (pA, pB, pB, pA),
            'Hai điểm $%s$ và $%s$ đều thuộc đoạn thẳng $%s%s$' % (pA, pB, pA, pB),
            'Đoạn thẳng $%s%s$ có hai đầu mút là $%s$ và $%s$' % (pA, pB, pA, pB),
        ]
        loigiai = ('Đoạn thẳng $%s%s$ bị giới hạn bởi hai đầu mút $%s$ và $%s$, không kéo dài mãi về hai phía (chỉ có đường thẳng $%s%s$ mới kéo dài mãi về hai phía).' % (pA, pB, pA, pB, pA, pB))
    return _p1_wrap(noidungcauhoi, da, ds, loigiai)
