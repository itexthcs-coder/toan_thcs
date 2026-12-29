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

def bt_dang14_p1_b1_c8_hh6(self):
    pts = random.sample(['A', 'B', 'C', 'M', 'N', 'P', 'X', 'Y', 'Z'], 3)
    p1, p2, p3 = pts[0], pts[1], pts[2]
    lines = random.sample(['a', 'b', 'c', 'm', 'n', 'p'], 3)
    l1, l2, l3 = lines[0], lines[1], lines[2]
    mode = random.choice(['from_3pts', 'max_inter', 'concurrent'])
    if mode == 'from_3pts':
        noidungcauhoi = ('Cho ba điểm $%s, %s, %s$ không thẳng hàng. Vẽ các đường thẳng đi qua từng cặp điểm trong ba điểm đó. Số đường thẳng vẽ được và vị trí tương đối của chúng là' % (p1, p2, p3))
        da = 'Có $3$ đường thẳng và chúng đôi một cắt nhau'
        ds = [
            'Có $3$ đường thẳng và chúng đôi một song song',
            'Có $2$ đường thẳng và chúng cắt nhau tại $1$ điểm',
            'Có $6$ đường thẳng phân biệt đôi một cắt nhau',
        ]
        loigiai = ('Qua hai điểm phân biệt vẽ được một đường thẳng nên với ba điểm không thẳng hàng $%s, %s, %s$, ta vẽ được $3$ đường thẳng phân biệt là $%s%s$, $%s%s$, $%s%s$. Hai đường thẳng bất kì trong ba đường thẳng này đều có một điểm chung (lần lượt là $%s, %s, %s$), nên chúng đôi một cắt nhau.' % (p1, p2, p3, p1, p2, p2, p3, p1, p3, p2, p3, p1))
    elif mode == 'max_inter':
        noidungcauhoi = ('Cho ba đường thẳng phân biệt $%s, %s, %s$ đôi một cắt nhau và không cùng đi qua một điểm. Tổng số giao điểm của ba đường thẳng đó là' % (l1, l2, l3))
        da = '$3$'
        ds = ['$1$', '$2$', '$6$']
        loigiai = ('Ba đường thẳng $%s, %s, %s$ đôi một cắt nhau tạo thành $3$ cặp đường thẳng ($%s$ và $%s$; $%s$ và $%s$; $%s$ và $%s$). Vì chúng không cùng đi qua một điểm nên ba giao điểm này phân biệt. Do đó có tất cả $3$ giao điểm.' % (l1, l2, l3, l1, l2, l2, l3, l1, l3))
    else:
        noidungcauhoi = ('Cho ba đường thẳng phân biệt $%s, %s, %s$ cùng đi qua một điểm $O$. Có tất cả bao nhiêu giao điểm tạo bởi ba đường thẳng đó?' % (l1, l2, l3))
        da = '$1$'
        ds = ['$3$', '$2$', '$0$']
        loigiai = ('Vì hai đường thẳng phân biệt cắt nhau có duy nhất $1$ giao điểm và cả ba đường thẳng $%s, %s, %s$ đều đi qua điểm $O$, nên hai đường thẳng bất kì trong ba đường thẳng đó đều cắt nhau tại $O$. Vậy chỉ có đúng $1$ giao điểm là điểm $O$.' % (l1, l2, l3))
    return _p1_wrap(noidungcauhoi, da, ds, loigiai)
