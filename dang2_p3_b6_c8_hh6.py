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


def bt_dang2_p3_b6_c8_hh6(self):
    v = random.choice(['O', 'A', 'M'])
    wrong_read = random.choice([25, 35, 40, 45, 55, 65, 115, 125, 135, 145])
    true_deg = 180 - wrong_read
    ask = random.choice(['true', 'diff'])
    if ask == 'true':
        kq_str = str(true_deg)
        noidungcauhoi = ('Khi đo góc $\\widehat{x%sy}$ bằng thước đo góc, tia $%sx$ đi qua vạch $0$ ở vòng cung ngoài, nhưng bạn An lại đọc nhầm số đo của tia $%sy$ trên vòng cung trong là $%d^\\circ$. Hỏi số đo đúng của góc $\\widehat{x%sy}$ là bao nhiêu độ?' % (v, v, v, wrong_read, v))
        loigiai = ('Tổng hai số ghi ở cùng một vạch trên hai vòng cung của thước đo góc luôn bằng $180$.\\\\\nVì bạn An đọc nhầm vòng cung đối diện được $%d^\\circ$ nên số đo đúng trên vòng cung của tia $%sx$ là: $180^\\circ - %d^\\circ = %d^\\circ$.\\\\\nVậy số đo đúng là $%d$.' % (wrong_read, v, wrong_read, true_deg, true_deg))
    else:
        diff = abs(true_deg - wrong_read)
        kq_str = str(diff)
        noidungcauhoi = ('Khi đo góc $\\widehat{x%sy}$, tia $%sx$ đi qua vạch $0$ ở vòng cung trong, nhưng bạn Bình đọc nhầm chỉ số của tia $%sy$ ở vòng cung ngoài được $%d^\\circ$. Hỏi số đo bạn Bình đọc được chênh lệch bao nhiêu độ so với số đo đúng của góc $\\widehat{x%sy}$?' % (v, v, v, wrong_read, v))
        loigiai = ('Số đo đúng của góc $\\widehat{x%sy}$ là: $180^\\circ - %d^\\circ = %d^\\circ$.\\\\\nĐộ chênh lệch giữa số đo đọc nhầm và số đo đúng là: $|%d^\\circ - %d^\\circ| = %d^\\circ$.\\\\\nVậy đáp án là $%d$.' % (v, wrong_read, true_deg, wrong_read, true_deg, diff, diff))
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)
