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

def bt_dang1_p1_b1_c8_hh6(self):
    pts = random.sample(['A', 'B', 'C', 'D', 'E', 'H', 'K', 'M', 'N', 'P', 'Q'], 4)
    lines = random.sample(['a', 'b', 'c', 'd', 'm', 'n', 'p', 'q', 'x', 'y'], 4)
    mode = random.choice(['pair', 'pick_line', 'pick_point'])
    if mode == 'pair':
        p1, p2 = pts[0], pts[1]
        l1, l2 = lines[0], lines[1]
        noidungcauhoi = ('Theo quy ước trong hình học, cách viết nào sau đây dùng đúng chữ cái đặt tên cho hai điểm và hai đường thẳng tương ứng?')
        da = 'Điểm $%s, %s$; đường thẳng $%s, %s$' % (p1, p2, l1, l2)
        ds = [
            'Điểm $%s, %s$; đường thẳng $%s, %s$' % (l1, l2, p1, p2),
            'Điểm $%s, %s$; đường thẳng $%s, %s$' % (p1, l1, p2, l2),
            'Điểm $%s, %s$; đường thẳng $%s, %s$' % (l1, p2, l2, p1),
        ]
        loigiai = ('Trong hình học, ta thường dùng chữ cái in hoa ($%s, %s$) để đặt tên cho điểm và chữ cái thường ($%s, %s$) để đặt tên cho đường thẳng. Vậy đáp án đúng là điểm $%s, %s$; đường thẳng $%s, %s$.' % (p1, p2, l1, l2, p1, p2, l1, l2))
    elif mode == 'pick_line':
        u1, u2, u3 = pts[0], pts[1], pts[2]
        l1 = lines[0]
        items = [u1, u2, u3, l1]
        random.shuffle(items)
        noidungcauhoi = ('Trong các kí hiệu $%s, %s, %s, %s$, kí hiệu nào thường được dùng để đặt tên cho một đường thẳng?' % (items[0], items[1], items[2], items[3]))
        da = '$%s$' % l1
        ds = ['$%s$' % u1, '$%s$' % u2, '$%s$' % u3]
        loigiai = ('Người ta thường dùng chữ cái thường để đặt tên cho một đường thẳng và chữ cái in hoa để đặt tên cho một điểm. Trong bốn kí hiệu đã cho, $%s$ là chữ cái thường nên dùng để đặt tên đường thẳng.' % l1)
    else:
        l1, l2, l3 = lines[0], lines[1], lines[2]
        u1 = pts[0]
        items = [l1, l2, l3, u1]
        random.shuffle(items)
        noidungcauhoi = ('Trong các kí hiệu $%s, %s, %s, %s$, kí hiệu nào thường được dùng để đặt tên cho một điểm?' % (items[0], items[1], items[2], items[3]))
        da = '$%s$' % u1
        ds = ['$%s$' % l1, '$%s$' % l2, '$%s$' % l3]
        loigiai = ('Người ta thường dùng chữ cái in hoa để đặt tên cho điểm và chữ cái thường để đặt tên cho đường thẳng. Trong bốn kí hiệu đã cho, $%s$ là chữ cái in hoa nên dùng để đặt tên điểm.' % u1)
    return _p1_wrap(noidungcauhoi, da, ds, loigiai)
