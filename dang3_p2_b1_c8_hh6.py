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


def _build_tfn_content(noidungcauhoi, pairs):
    while True:
        chosen = [random.choice(p) for p in pairs]
        cnt = sum(1 for o, _ in chosen if o.startswith('\\True '))
        if 1 <= cnt <= 3:
            break
    random.shuffle(chosen)
    sa = [o for o, _ in chosen]
    ss = [lg for _, lg in chosen]
    return ('\\begin{minipage}{\\textwidth} \n'
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n'
            '\\choiceTFn \n'
            '{' + str(sa[0]) + '}\n'
            '{' + str(sa[1]) + '}\n'
            '{' + str(sa[2]) + '}\n'
            '{' + str(sa[3]) + '}\n'
            '\\loigiai{ \n'
            '\\begin{enumEX}[a)]{1} \n'
            '\\item ' + str(ss[0]) + '\n'
            '\\item ' + str(ss[1]) + '\n'
            '\\item ' + str(ss[2]) + '\n'
            '\\item ' + str(ss[3]) + '\n'
            '\\end{enumEX}} \n'
            '\\end{ex}\n \\end{minipage}\n\n')

def bt_dang3_p2_b1_c8_hh6(self):
    l1, l2 = random.sample(['a', 'b', 'c', 'd', 'm', 'n', 'x', 'y'], 2)
    p1, p2 = random.sample(['I', 'K', 'M', 'N', 'O', 'P'], 2)
    noidungcauhoi = ('Xét hai đường thẳng phân biệt $%s$ và $%s$ trong mặt phẳng.' % (l1, l2))
    pair1 = (
        ('\\True Nếu $%s$ và $%s$ không có điểm chung nào thì $%s // %s$' % (l1, l2, l1, l2),
         'Đúng. Theo định nghĩa, hai đường thẳng không có điểm chung nào là hai đường thẳng song song, kí hiệu $%s // %s$.' % (l1, l2)),
        ('Nếu $%s$ và $%s$ không có điểm chung nào thì chúng cắt nhau tại vô cực' % (l1, l2),
         'Sai. Hai đường thẳng không có điểm chung nào được gọi là hai đường thẳng song song, không cắt nhau.'),
    )
    pair2 = (
        ('\\True Nếu $%s \\in %s$ và $%s \\in %s$ thì $%s$ và $%s$ cắt nhau tại giao điểm $%s$' % (p1, l1, p1, l2, l1, l2, p1),
         'Đúng. Hai đường thẳng phân biệt $%s$ và $%s$ chỉ có thể có nhiều nhất $1$ điểm chung, nên nếu cùng đi qua $%s$ thì chúng cắt nhau tại $%s$.' % (l1, l2, p1, p1)),
        ('Nếu $%s$ và $%s$ cắt nhau tại $%s$ thì chúng có thể có thêm điểm chung $%s$ khác $%s$' % (l1, l2, p1, p2, p1),
         'Sai. Nếu hai đường thẳng có từ $2$ điểm chung phân biệt trở lên thì chúng trùng nhau, trái với giả thiết $%s$ và $%s$ phân biệt.' % (l1, l2)),
    )
    pair3 = (
        ('\\True Số điểm chung của hai đường thẳng phân biệt $%s$ và $%s$ chỉ có thể bằng $0$ hoặc $1$' % (l1, l2),
         'Đúng. Hai đường thẳng phân biệt hoặc song song ($0$ điểm chung), hoặc cắt nhau ($1$ điểm chung).'),
        ('Hai đường thẳng phân biệt $%s$ và $%s$ có thể có đúng $2$ điểm chung' % (l1, l2),
         'Sai. Qua hai điểm phân biệt chỉ có một và chỉ một đường thẳng, nên không có hai đường thẳng phân biệt nào cùng đi qua $2$ điểm.'),
    )
    pair4 = (
        ('\\True Nếu $%s // %s$ và điểm $%s \\in %s$ thì điểm $%s \\notin %s$' % (l1, l2, p2, l1, p2, l2),
         'Đúng. Vì $%s // %s$ nên hai đường thẳng không có điểm chung nào, do đó mọi điểm thuộc $%s$ đều không thuộc $%s$.' % (l1, l2, l1, l2)),
        ('Nếu $%s // %s$ và điểm $%s \\in %s$ thì có thể xảy ra trường hợp $%s \\in %s$' % (l1, l2, p2, l1, p2, l2),
         'Sai. Nếu vừa $%s \\in %s$ vừa $%s \\in %s$ thì $%s$ là điểm chung của $%s$ và $%s$, suy ra chúng cắt nhau chứ không song song.' % (p2, l1, p2, l2, p2, l1, l2)),
    )
    return _build_tfn_content(noidungcauhoi, [pair1, pair2, pair3, pair4])
