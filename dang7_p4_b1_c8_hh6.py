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

def bt_dang7_p4_b1_c8_hh6(self):
    n = random.choice([6, 7, 8, 9, 10])
    max_g = int(sp.binomial(n, 2))
    loss_par = 1
    loss_conc = int(sp.binomial(3, 2)) - 1
    actual_g = max_g - loss_par - loss_conc
    diff = max_g - actual_g
    noidungcauhoi = (
        'Cho $%d$ đường thẳng phân biệt trong mặt phẳng.\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Tính số giao điểm nhiều nhất có thể tạo thành từ $%d$ đường thẳng đó và nêu điều kiện để đạt được số giao điểm này.\n'
        '\\item Nếu trong $%d$ đường thẳng đã cho có đúng $2$ đường thẳng song song với nhau, $3$ đường thẳng khác cùng đi qua một điểm $O$ (và không song song với $2$ đường thẳng trên), các đường thẳng còn lại không song song với bất kì đường nào và ngoài $O$ không có ba đường nào khác đồng quy thì có tất cả bao nhiêu giao điểm? Số giao điểm này ít hơn số giao điểm tối đa ở câu a) bao nhiêu giao điểm?\n'
        '\\end{enumEX}'
    ) % (n, n, n)
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Để $%d$ đường thẳng tạo ra nhiều giao điểm nhất thì hai đường thẳng bất kì đều cắt nhau và không có ba đường thẳng nào cùng đi qua một điểm.\\\\\n'
        'Số giao điểm nhiều nhất là: $\\dfrac{%d \\cdot %d}{2} = %d$ (giao điểm).\n'
        '\\item So với trường hợp tối đa ở câu a):\\\\\n'
        '- Hai đường thẳng song song không cắt nhau nên giảm đi $1$ giao điểm.\\\\\n'
        '- Ba đường thẳng cùng đi qua $O$ chỉ tạo ra $1$ giao điểm là $O$ thay vì $\\dfrac{3 \\cdot 2}{2} = 3$ giao điểm, nên giảm đi $3 - 1 = 2$ giao điểm.\\\\\n'
        'Vậy số giao điểm tạo thành là: $%d - 1 - 2 = %d$ (giao điểm), ít hơn câu a) là $%d - %d = %d$ (giao điểm).\n'
        '\\end{enumEX}'
    ) % (n, n, n - 1, max_g, max_g, actual_g, max_g, actual_g, diff)
    return _p4_wrap(noidungcauhoi, loigiai)
