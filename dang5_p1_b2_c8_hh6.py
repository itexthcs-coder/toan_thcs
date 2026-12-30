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

def bt_dang5_p1_b2_c8_hh6(self):
    pO = random.choice(['O', 'I', 'M', 'K', 'A', 'E'])
    pair = random.choice([('x', 'y'), ('u', 'v'), ('m', 'n'), ('a', 'b')])
    lx, ly = pair
    tikz = (
        '\\begin{center}\n'
        '\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
        '\\coordinate (O) at (2.8,1.0);\n'
        '\\draw[line width=1pt] (0.2,1.0)--(5.4,1.0);\n'
        '\\node[left] at (0.2,1.0) {$%s$};\n'
        '\\node[right] at (5.4,1.0) {$%s$};\n'
        '\\fill (O) circle (1pt) node[below] {$%s$};\n'
        '\\end{tikzpicture}\n'
        '\\end{center}'
    ) % (lx, ly, pO)
    mode = random.choice(['fig', 'def'])
    if mode == 'fig':
        noidungcauhoi = ('Quan sát hình vẽ dưới đây. Hai tia nào sau đây là hai tia đối nhau?\\\\\n%s' % tikz)
        da = 'Tia $%s%s$ và tia $%s%s$' % (pO, lx, pO, ly)
        ds = [
            'Tia $%s%s$ và tia $%s%s$' % (lx, pO, ly, pO),
            'Tia $%s%s$ và tia $%s%s$' % (pO, lx, lx, ly),
            'Tia $%s%s$ và tia $%s%s$' % (lx, ly, ly, lx),
        ]
        loigiai = ('Điểm $%s$ nằm trên đường thẳng $%s%s$ chia đường thẳng thành hai tia chung gốc $%s$ nằm về hai phía khác nhau của $%s$ là tia $%s%s$ và tia $%s%s$. Hai tia đó gọi là hai tia đối nhau.' % (pO, lx, ly, pO, pO, pO, lx, pO, ly))
    else:
        noidungcauhoi = ('Phát biểu nào sau đây đúng về hai tia đối nhau?')
        da = 'Là hai tia chung gốc và cùng tạo thành một đường thẳng'
        ds = [
            'Là hai tia không có điểm chung nào',
            'Là hai tia bất kì cùng nằm trên một đường thẳng dù khác gốc',
            'Là hai tia chỉ có duy nhất một điểm chung nhưng không nằm trên cùng một đường thẳng',
        ]
        loigiai = ('Theo định nghĩa: Điểm $O$ nằm trên đường thẳng $xy$ chia đường thẳng thành hai tia $Ox$ và $Oy$; hai tia $Ox$ và $Oy$ gọi là hai tia đối nhau. Như vậy hai tia đối nhau là hai tia chung gốc và tạo thành một đường thẳng.')
    return _p1_wrap(noidungcauhoi, da, ds, loigiai)
