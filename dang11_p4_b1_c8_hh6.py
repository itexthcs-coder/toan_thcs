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


def _p4_wrap(noidungcauhoi, loigiai):
    return ('\\begin{minipage}{\\textwidth} \n'
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n'
            '\\end{ex}\n \\end{minipage} \n\n')

def bt_dang11_p4_b1_c8_hh6(self):
    n = random.choice([8, 9, 10, 11, 12])
    k1 = 3
    k2 = random.choice([3, 4])
    c_n = int(sp.binomial(n, 2))
    loss1 = int(sp.binomial(k1, 2)) - 1
    loss2 = int(sp.binomial(k2, 2)) - 1
    ans = c_n - loss1 - loss2
    noidungcauhoi = (
        'Cho $%d$ đường thẳng phân biệt đôi một cắt nhau trong mặt phẳng. Trong đó có $%d$ đường thẳng cùng đi qua điểm $I$, có $%d$ đường thẳng khác (không trùng với $%d$ đường thẳng trên) cùng đi qua điểm $K$ ($K \\ne I$). Ngoài hai điểm $I$ và $K$, không có ba đường thẳng nào khác cùng đi qua một điểm.\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tính số giao điểm bị giảm đi tại điểm $I$ và tại điểm $K$ so với trường hợp không có ba đường thẳng nào đồng quy.\n'
        '\\item Tính tổng số giao điểm tạo thành bởi $%d$ đường thẳng đã cho.\n'
        '\\end{enumEX}'
    ) % (n, k1, k2, k1, n)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Số giao điểm bị giảm đi tại mỗi điểm đồng quy là:\\\\\n'
        '- Tại $I$: có $%d$ đường thẳng cùng đi qua $I$ nên chỉ tạo $1$ giao điểm thay vì $\\dfrac{%d \\cdot %d}{2} = %d$ giao điểm; giảm đi $%d - 1 = %d$ (giao điểm).\\\\\n'
        '- Tại $K$: có $%d$ đường thẳng cùng đi qua $K$ nên chỉ tạo $1$ giao điểm thay vì $\\dfrac{%d \\cdot %d}{2} = %d$ giao điểm; giảm đi $%d - 1 = %d$ (giao điểm).\n'
        '\\item Nếu không có ba đường thẳng nào đồng quy thì $%d$ đường thẳng đôi một cắt nhau tạo thành: $\\dfrac{%d \\cdot %d}{2} = %d$ (giao điểm).\\\\\n'
        'Vậy tổng số giao điểm thực tế là: $%d - %d - %d = %d$ (giao điểm).\n'
        '\\end{enumEX}'
    ) % (k1, k1, k1 - 1, loss1 + 1, loss1 + 1, loss1, k2, k2, k2 - 1, loss2 + 1, loss2 + 1, loss2, n, n, n - 1, c_n, c_n, loss1, loss2, ans)
    return _p4_wrap(noidungcauhoi, loigiai)
