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
def bt_dang15_p1_b4_c8_hh6(self):
    pts = random.sample(['M', 'N', 'K', 'A', 'B', 'I'], 3)
    pM, pN, pK = pts
    om = random.choice([4, 5, 6])
    on = om + random.choice([2, 4, 6])
    mn = om + on
    mk = mn // 2
    ok = abs(on - mk)
    ask_ok = random.choice([True, False])
    if ask_ok:
        noidungcauhoi = ('Cho điểm $%s$ trên tia $Om$ sao cho $O%s = %d\\text{ cm}$. Gọi $%s$ là điểm trên tia đối của tia $Om$ và cách $O$ một khoảng bằng $%d\\text{ cm}$. Gọi $%s$ là trung điểm của đoạn thẳng $%s%s$. Độ dài đoạn thẳng $O%s$ bằng bao nhiêu?' % (pM, pM, om, pN, on, pK, pM, pN, pK))
        da = '$%d\\text{ cm}$' % ok
        ds = [
            '$%d\\text{ cm}$' % mk,
            '$%d\\text{ cm}$' % (ok + 1),
            '$%d\\text{ cm}$' % (ok + 2) if ok + 2 != mk else '$%d\\text{ cm}$' % (ok + 3),
        ]
        loigiai = ('Vì $%s, %s$ nằm trên hai tia đối nhau gốc $O$ nên $O$ nằm giữa $%s$ và $%s$, suy ra $%s%s = O%s + O%s = %d + %d = %d\\text{ cm}$.\\\\\nVì $%s$ là trung điểm của $%s%s$ nên $%s%s = %s%s = \\dfrac{%d}{2} = %d\\text{ cm}$.\\\\\nTrên tia $O%s$ (tia đối của $Om$), vì $%s%s = %d\\text{ cm} < %d\\text{ cm} = O%s$ nên $%s$ nằm giữa $O$ và $%s$, suy ra $O%s = O%s - %s%s = %d - %d = %d\\text{ (cm)}$.' % (pM, pN, pM, pN, pM, pN, pM, pN, om, on, mn, pK, pM, pN, pK, pM, pK, pN, mn, mk, pN, pK, pN, mk, on, pN, pK, pN, pK, pN, pK, pN, on, mk, ok))
    else:
        noidungcauhoi = ('Cho điểm $%s$ trên tia $Om$ sao cho $O%s = %d\\text{ cm}$. Gọi $%s$ là điểm trên tia đối của tia $Om$ và cách $O$ một khoảng bằng $%d\\text{ cm}$. Gọi $%s$ là trung điểm của đoạn thẳng $%s%s$. Độ dài đoạn thẳng $%s%s$ bằng bao nhiêu?' % (pM, pM, om, pN, on, pK, pM, pN, pM, pK))
        da = '$%d\\text{ cm}$' % mk
        ds = [
            '$%d\\text{ cm}$' % ok,
            '$%d\\text{ cm}$' % mn,
            '$%d\\text{ cm}$' % (mk + 2),
        ]
        loigiai = ('Vì $%s, %s$ nằm trên hai tia đối nhau gốc $O$ nên $O$ nằm giữa $%s$ và $%s$, suy ra $%s%s = %d + %d = %d\\text{ cm}$.\\\\\nVì $%s$ là trung điểm của $%s%s$ nên $%s%s = \\dfrac{%d}{2} = %d\\text{ (cm)}$.' % (pM, pN, pM, pN, pM, pN, om, on, mn, pK, pM, pN, pM, pK, mn, mk))
    return _p1_wrap(noidungcauhoi, da, ds, loigiai)
