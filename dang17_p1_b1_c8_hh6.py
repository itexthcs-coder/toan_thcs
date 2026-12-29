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

def bt_dang17_p1_b1_c8_hh6(self):
    d = random.choice(['d', 'm', 'a', 'b'])
    pts = random.sample(['A', 'B', 'C', 'M', 'N', 'P', 'Q', 'I', 'K'], 4)
    p1, p2, p3, p4 = pts[0], pts[1], pts[2], pts[3]
    mode = random.choice(['no_solution', 'unique_solution'])
    if mode == 'no_solution':
        noidungcauhoi = ('Cho đường thẳng $%s$ và hai điểm phân biệt $%s, %s$ không thuộc $%s$. Trong trường hợp nào thì \\textbf{không} tìm được điểm $%s$ trên đường thẳng $%s$ sao cho ba điểm $%s, %s, %s$ thẳng hàng?' % (d, p1, p2, d, p3, d, p1, p2, p3))
        da = 'Đường thẳng $%s%s$ song song với đường thẳng $%s$ ($%s%s // %s$)' % (p1, p2, d, p1, p2, d)
        ds = [
            'Đường thẳng $%s%s$ cắt đường thẳng $%s$ tại điểm $%s$' % (p1, p2, d, p4),
            'Hai điểm $%s$ và $%s$ nằm về hai phía khác nhau đối với $%s$' % (p1, p2, d),
            'Hai điểm $%s$ và $%s$ nằm về cùng một phía đối với $%s$ nhưng đường thẳng $%s%s$ cắt $%s$' % (p1, p2, d, p1, p2, d),
        ]
        loigiai = ('Để ba điểm $%s, %s, %s$ thẳng hàng thì điểm $%s$ phải nằm trên đường thẳng $%s%s$.\\\\\nMà $%s$ cũng thuộc đường thẳng $%s$, nên $%s$ là điểm chung của đường thẳng $%s%s$ và đường thẳng $%s$.\\\\\nNếu $%s%s // %s$ thì hai đường thẳng này không có điểm chung nào, nên không tìm được điểm $%s$ thỏa mãn đề bài.' % (p1, p2, p3, p3, p1, p2, p3, d, p3, p1, p2, d, p1, p2, d, p3))
    else:
        noidungcauhoi = ('Cho đường thẳng $%s$ và hai điểm phân biệt $%s, %s$ không thuộc $%s$. Biết rằng đường thẳng $%s%s$ cắt đường thẳng $%s$ tại điểm $%s$. Có bao nhiêu điểm $%s$ thuộc $%s$ sao cho ba điểm $%s, %s, %s$ thẳng hàng?' % (d, p1, p2, d, p1, p2, d, p4, p3, d, p1, p2, p3))
        da = 'Có duy nhất $1$ điểm $%s$ (chính là điểm $%s$)' % (p3, p4)
        ds = [
            'Không có điểm $%s$ nào' % p3,
            'Có đúng $2$ điểm $%s$ phân biệt' % p3,
            'Có vô số điểm $%s$ trên đường thẳng $%s$' % (p3, d),
        ]
        loigiai = ('Ba điểm $%s, %s, %s$ thẳng hàng khi và chỉ khi $%s$ thuộc đường thẳng $%s%s$. Vì $%s$ đồng thời thuộc $%s$, nên $%s$ phải là giao điểm của hai đường thẳng $%s%s$ và $%s$. Do hai đường thẳng cắt nhau chỉ có một giao điểm duy nhất là $%s$, nên có duy nhất $1$ điểm $%s$ là điểm $%s$.' % (p1, p2, p3, p3, p1, p2, p3, d, p3, p1, p2, d, p4, p3, p4))
    return _p1_wrap(noidungcauhoi, da, ds, loigiai)
