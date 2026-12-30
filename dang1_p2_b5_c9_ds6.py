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


def _build_tfn_content(noidungcauhoi, pairs):
    while True:
        chosen = [random.choice(p) for p in pairs]
        cnt = sum(1 for o, _ in chosen if o.startswith('\\True '))
        if 1 <= cnt <= 3:
            break
    random.shuffle(chosen)
    sa = [o for o, _ in chosen]
    ss = [lg for _, lg in chosen]
    return ('\\begin{minipage}{\\textwidth} \n' +
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n' +
            '\\choiceTFn \n' +
            '{' + str(sa[0]) + '}\n' +
            '{' + str(sa[1]) + '}\n' +
            '{' + str(sa[2]) + '}\n' +
            '{' + str(sa[3]) + '}\n' +
            '\\loigiai{ \n' +
            '\\begin{enumEX}[a)]{1} \n' +
            '\\item ' + str(ss[0]) + '\n' +
            '\\item ' + str(ss[1]) + '\n' +
            '\\item ' + str(ss[2]) + '\n' +
            '\\item ' + str(ss[3]) + '\n' +
            '\\end{enumEX}} \n' +
            '\\end{ex}\n \\end{minipage}\n\n')

def bt_dang1_p2_b5_c9_ds6(self):
    noidungcauhoi = 'Xét tính đúng sai của các khẳng định sau về kết quả có thể và sự kiện trong phép thử ngẫu nhiên:'
    p1 = (
        ('\\True Khi gieo một con xúc xắc cân đối $6$ mặt, ta không thể đoán chắc chắn trước số chấm xuất hiện ở mỗi lần gieo',
         'Đúng. Phép thử ngẫu nhiên có tính không đoán trước được kết quả cụ thể của mỗi lần thực hiện.'),
        ('Khi gieo một con xúc xắc cân đối $6$ mặt, ta luôn biết chắc chắn trước mặt xuất hiện ở lần gieo tiếp theo',
         'Sai. Không thể dự đoán chắc chắn kết quả cụ thể của một phép thử ngẫu nhiên.'),
    )
    p2 = (
        ('\\True Gieo một con xúc xắc $6$ lần được tập các số chấm $\\{1; 3; 5\\}$ không có nghĩa tập tất cả các kết quả có thể của con xúc xắc chỉ gồm $\\{1; 3; 5\\}$',
         'Đúng. Tập kết quả của $6$ lần thử chỉ là một mẫu hữu hạn; tập tất cả các kết quả có thể vẫn là $\\{1; 2; 3; 4; 5; 6\\}$.'),
        ('Nếu gieo một con xúc xắc $10$ lần mà chưa lần nào ra mặt $6$ thì mặt $6$ không thuộc tập kết quả có thể của phép thử',
         'Sai. Mặt $6$ vẫn là một kết quả có thể xuất hiện ở các lần gieo tiếp theo.'),
    )
    p3 = (
        ('\\True Trong một phép thử, một sự kiện có thể xảy ra hoặc không xảy ra tùy thuộc vào kết quả thu được',
         'Đúng. Tính xảy ra hay không xảy ra của sự kiện phụ thuộc vào kết quả của phép thử.'),
        ('Một sự kiện đã được định nghĩa trong thí nghiệm thì bắt buộc lúc nào cũng phải xảy ra ở mọi lần thử',
         'Sai. Một sự kiện có thể xảy ra hoặc không xảy ra tùy vào kết quả mỗi lần thực hiện.'),
    )
    p4 = (
        ('\\True Một hộp gồm $3$ thẻ ghi số $1$ và $5$ thẻ ghi số $2$ thì khi rút ngẫu nhiên $1$ thẻ để quan sát số chỉ có $2$ kết quả có thể là $1$ và $2$',
         'Đúng. Số lượng các thẻ giống số không làm tăng số giá trị kết quả có thể phân biệt.'),
        ('Một hộp có $8$ thẻ ghi các số $1$ hoặc $2$ thì khi rút $1$ thẻ luôn có đúng $8$ giá trị số khác nhau có thể xảy ra',
         'Sai. Chỉ có $2$ kết quả có thể về số ghi trên thẻ là $1$ hoặc $2$.'),
    )
    return _build_tfn_content(noidungcauhoi, [p1, p2, p3, p4])
