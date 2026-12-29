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

def bt_dang15_p1_b1_c8_hh6(self):
    pts = random.sample(['A', 'B', 'C', 'D', 'M', 'N', 'P', 'Q', 'E', 'F'], 4)
    p1, p2, p3, p4 = pts[0], pts[1], pts[2], pts[3]
    mode = random.choice(['no_three_collinear', 'three_collinear', 'all_collinear'])
    if mode == 'no_three_collinear':
        ans = int(sp.binomial(4, 2))
        noidungcauhoi = ('Cho bốn điểm $%s, %s, %s, %s$, trong đó không có ba điểm nào thẳng hàng. Cứ qua hai điểm ta vẽ một đường thẳng. Hỏi vẽ được tất cả bao nhiêu đường thẳng?' % (p1, p2, p3, p4))
        da = '$%d$' % ans
        ds = ['$4$', '$5$', '$8$']
        loigiai = ('Vì không có ba điểm nào thẳng hàng nên cứ mỗi cặp hai điểm khác nhau sẽ cho một đường thẳng riêng biệt. Ta đếm được $%d$ đường thẳng là: $%s%s, %s%s, %s%s, %s%s, %s%s, %s%s$.' % (ans, p1, p2, p1, p3, p1, p4, p2, p3, p2, p4, p3, p4))
    elif mode == 'three_collinear':
        ans = 4
        noidungcauhoi = ('Cho bốn điểm $%s, %s, %s, %s$, trong đó ba điểm $%s, %s, %s$ thẳng hàng và điểm $%s$ không nằm trên đường thẳng đó. Vẽ được tất cả bao nhiêu đường thẳng đi qua các cặp điểm trong bốn điểm đã cho?' % (p1, p2, p3, p4, p1, p2, p3, p4))
        da = '$%d$' % ans
        ds = ['$6$', '$3$', '$5$']
        loigiai = ('Qua ba điểm thẳng hàng $%s, %s, %s$ chỉ vẽ được duy nhất $1$ đường thẳng (đường thẳng $%s%s$).\\\\\nNối điểm $%s$ với mỗi điểm $%s, %s, %s$ ta được thêm $3$ đường thẳng phân biệt là $%s%s$, $%s%s$, $%s%s$.\\\\\nVậy tất cả vẽ được $1 + 3 = 4$ đường thẳng.' % (p1, p2, p3, p1, p2, p4, p1, p2, p3, p4, p1, p4, p2, p4, p3))
    else:
        ans = 1
        noidungcauhoi = ('Cho bốn điểm phân biệt $%s, %s, %s, %s$ cùng nằm trên một đường thẳng $d$. Số đường thẳng phân biệt đi qua ít nhất hai trong bốn điểm trên là' % (p1, p2, p3, p4))
        da = '$%d$' % ans
        ds = ['$6$', '$4$', '$3$']
        loigiai = ('Vì cả bốn điểm $%s, %s, %s, %s$ cùng nằm trên đường thẳng $d$, nên đường thẳng đi qua hai điểm bất kì trong bốn điểm trên đều trùng với đường thẳng $d$. Do đó chỉ có duy nhất $1$ đường thẳng.' % (p1, p2, p3, p4))
    return _p1_wrap(noidungcauhoi, da, ds, loigiai)
