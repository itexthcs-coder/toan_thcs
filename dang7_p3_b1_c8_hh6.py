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


def _p3_wrap(noidungcauhoi, kq_str, loigiai):
    assert 1 <= len(kq_str) <= 4, 'Answer exceeds 4 chars: ' + str(kq_str)
    dapan = '\\shortans[0]{$%s$}\n' % kq_str
    return ('\\begin{minipage}{\\textwidth} \n' +
            '\\begin{ex}\n' +
            str(noidungcauhoi) + '\n' + str(dapan) +
            '\\loigiai{ \n' + str(loigiai) + '}\n' +
            '\\end{ex}\n \\end{minipage} \n\n')

def bt_dang7_p3_b1_c8_hh6(self):
    a = random.choice([2, 3, 4, 5])
    b = random.choice([2, 3, 4, 5])
    c = random.choice([2, 3, 4])
    ans = a * b + b * c + c * a
    kq_str = str(ans)
    noidungcauhoi = ('Trong mặt phẳng cho ba nhóm đường thẳng phân biệt: nhóm thứ nhất gồm $%d$ đường thẳng đôi một song song, nhóm thứ hai gồm $%d$ đường thẳng đôi một song song, nhóm thứ ba gồm $%d$ đường thẳng đôi một song song. Biết hai đường thẳng bất kì thuộc hai nhóm khác nhau luôn cắt nhau và không có ba đường thẳng nào cùng đi qua một điểm. Tính tổng số giao điểm tạo thành bởi tất cả các đường thẳng trên.' % (a, b, c))
    loigiai = (
        'Các đường thẳng trong cùng một nhóm song song với nhau nên không có giao điểm nào.\\\\\n'
        'Số giao điểm giữa các nhóm đường thẳng là:\\\\\n'
        '- Giữa nhóm thứ nhất và nhóm thứ hai: $%d \\cdot %d = %d$ (giao điểm).\\\\\n'
        '- Giữa nhóm thứ hai và nhóm thứ ba: $%d \\cdot %d = %d$ (giao điểm).\\\\\n'
        '- Giữa nhóm thứ ba và nhóm thứ nhất: $%d \\cdot %d = %d$ (giao điểm).\\\\\n'
        'Vì không có ba đường thẳng nào đồng quy nên mọi giao điểm trên đều phân biệt. Vậy tổng số giao điểm là: $%d + %d + %d = %d$ (giao điểm).'
    ) % (a, b, a * b, b, c, b * c, c, a, c * a, a * b, b * c, c * a, ans)
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)
