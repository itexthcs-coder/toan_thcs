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

def bt_dang8_p1_b1_c8_hh6(self):
    l1, l2 = random.sample(['a', 'b', 'c', 'd', 'm', 'n', 'p', 'q'], 2)
    mode = random.choice(['max_common', 'possible_counts'])
    if mode == 'max_common':
        noidungcauhoi = ('Hai đường thẳng phân biệt $%s$ và $%s$ có thể có nhiều nhất bao nhiêu điểm chung?' % (l1, l2))
        da = '$1$ điểm chung'
        ds = [
            '$2$ điểm chung',
            '$0$ điểm chung',
            'Vô số điểm chung',
        ]
        loigiai = ('Hai đường thẳng phân biệt chỉ có thể không có điểm chung nào (khi chúng song song) hoặc có đúng $1$ điểm chung (khi chúng cắt nhau). Nếu có từ $2$ điểm chung trở lên thì hai đường thẳng đó trùng nhau. Vậy hai đường thẳng phân biệt có nhiều nhất $1$ điểm chung.')
    else:
        noidungcauhoi = ('Số điểm chung có thể có của hai đường thẳng phân biệt $%s$ và $%s$ là' % (l1, l2))
        da = '$0$ hoặc $1$'
        ds = [
            '$0$, $1$ hoặc $2$',
            'Chỉ có thể bằng $1$',
            '$1$ hoặc vô số',
        ]
        loigiai = ('Hai đường thẳng phân biệt $%s$ và $%s$ có thể:\\\\\n- Song song với nhau: có $0$ điểm chung.\\\\\n- Cắt nhau: có $1$ điểm chung.\\\\\nDo đó số điểm chung có thể có của hai đường thẳng phân biệt là $0$ hoặc $1$.' % (l1, l2))
    return _p1_wrap(noidungcauhoi, da, ds, loigiai)
