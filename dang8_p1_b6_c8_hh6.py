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


def bt_dang8_p1_b6_c8_hh6(self):
    order = random.choice(['tang', 'giam'])
    if order == 'tang':
        noidungcauhoi = 'Thứ tự sắp xếp các góc sau theo số đo tăng dần là:'
        da = 'Góc nhọn, góc vuông, góc tù, góc bẹt'
        ds = [
            'Góc vuông, góc nhọn, góc tù, góc bẹt',
            'Góc nhọn, góc tù, góc vuông, góc bẹt',
            'Góc bẹt, góc tù, góc vuông, góc nhọn',
        ]
        loigiai = 'Vì $0^\\circ < \\text{góc nhọn} < 90^\\circ = \\text{góc vuông} < \\text{góc tù} < 180^\\circ = \\text{góc bẹt}$, nên thứ tự tăng dần là: góc nhọn, góc vuông, góc tù, góc bẹt.'
    else:
        noidungcauhoi = 'Thứ tự sắp xếp các góc sau theo số đo giảm dần là:'
        da = 'Góc bẹt, góc tù, góc vuông, góc nhọn'
        ds = [
            'Góc bẹt, góc vuông, góc tù, góc nhọn',
            'Góc tù, góc bẹt, góc vuông, góc nhọn',
            'Góc nhọn, góc vuông, góc tù, góc bẹt',
        ]
        loigiai = 'Vì $180^\\circ = \\text{góc bẹt} > \\text{góc tù} > 90^\\circ = \\text{góc vuông} > \\text{góc nhọn} > 0^\\circ$, nên thứ tự giảm dần là: góc bẹt, góc tù, góc vuông, góc nhọn.'
    return _p1_wrap(noidungcauhoi, da, ds, loigiai)
