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


def _p3_wrap(noidungcauhoi, kq_str, loigiai):
    assert 1 <= len(kq_str) <= 4, 'Answer exceeds 4 chars: ' + str(kq_str)
    dapan = '\\shortans[0]{$%s$}\n' % kq_str
    return ('\\begin{minipage}{\\textwidth} \n' +
            '\\begin{ex}\n' +
            str(noidungcauhoi) + '\n' + str(dapan) +
            '\\loigiai{ \n' + str(loigiai) + '}\n' +
            '\\end{ex}\n \\end{minipage} \n\n')


def bt_dang18_p3_b6_c8_hh6(self):
    a1 = random.choice([35, 42, 48, 55, 65])
    a2 = random.choice([30, 45, 50, 60])
    tot = a1 + a2
    rem = 180 - tot
    noidungcauhoi = ('Một rô-bốt thám hiểm đang hướng thẳng về phía Bắc theo tia $Ox$. Lần thứ nhất rô-bốt quay sang phải một góc $%d^\\circ$, lần thứ hai rô-bốt tiếp tục quay cùng chiều sang phải thêm một góc $%d^\\circ$ để hướng theo tia $Oy$. Hỏi rô-bốt cần quay cùng chiều sang phải thêm bao nhiêu độ nữa thì hướng đi của nó tạo với tia ban đầu $Ox$ một góc bẹt (tức quay ngược về phía Nam)?' % (a1, a2))
    kq_str = str(rem)
    loigiai = ('Sau hai lần quay cùng chiều, góc tạo bởi hướng đi $Oy$ và hướng ban đầu $Ox$ là: $%d^\\circ + %d^\\circ = %d^\\circ$.\\\\\nĐể tạo với $Ox$ một góc bẹt ($180^\\circ$), rô-bốt cần quay thêm một góc là: $180^\\circ - %d^\\circ = %d^\\circ$.\\\\\nVậy đáp án là $%d$.' % (a1, a2, tot, tot, rem, rem))
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)
