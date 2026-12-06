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

import google.generativeai as genai
from sympy.abc import x, y, z, t
import sys
import os
from PyQt5.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QPushButton, QLabel, QFileDialog, QMessageBox
)
from pdf2image import convert_from_path
from math import degrees
import openpyxl
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font
from openpyxl.utils import get_column_letter
from sympy import simplify, collect
from itertools import combinations
import itertools
from PyQt5.QtCore import QSettings
import sys
import os
import platform
import subprocess
import hashlib
import time
from datetime import datetime, timedelta
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QDialog, QLabel, QLineEdit, 
    QPushButton, QComboBox, QCheckBox, QTextEdit, QVBoxLayout, 
    QHBoxLayout, QGridLayout, QMessageBox, QColorDialog,
    QSplashScreen, QProgressBar
)
from PyQt5.QtCore import Qt, QSettings, QThread, pyqtSignal
from PyQt5.QtGui import QIcon, QPixmap, QFont
from PyQt5.QtGui import QFont, QBrush, QColor
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QSplitter, QTreeWidget, QTreeWidgetItem, QTextEdit, QLabel, 
    QSpacerItem, QSizePolicy, QStackedWidget, QPushButton, QCheckBox, QSpinBox,
    QScrollArea
)
from PyQt5.QtWidgets import QCheckBox
from PyQt5.QtGui import QPainter, QColor, QPen
from PyQt5.QtCore import Qt, QPropertyAnimation, pyqtProperty
from functools import wraps
import re
import uuid
import json, base64
from datetime import datetime
from nacl.signing import VerifyKey
from nacl.encoding import HexEncoder
from nacl.exceptions import BadSignatureError
### CÔNG CỤ
import sys
import numpy as np
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QPushButton, QDialog, 
    QVBoxLayout, QHBoxLayout, QTabWidget, QWidget, 
    QLabel, QSlider, QDoubleSpinBox, QGroupBox
)
from PyQt5.QtCore import Qt
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
from mpl_toolkits.mplot3d import Axes3D
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTreeWidget, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols,sqrt,evaluate,Subs,latex, Rational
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
from PyQt5.QtWidgets import QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox
from decimal import Decimal, ROUND_HALF_UP

def bt_dang19_p3_b4_c3_hh7(self):
    # Dạng 19 (Ứng dụng thực tế): Vận dụng tính chất hai đường thẳng song song và tia phân giác trong quy hoạch giao thông
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        g_nhon = random.choice([36, 40, 44, 48, 52, 56, 60, 64])
        g_tu = 180 - g_nhon
        g_re = g_tu // 2
        kq_str = str(g_re)

        hinh_ve = (
            "\\begin{center}\n"
            "\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
            "\\coordinate (A) at (1.5,0);\n"
            "\\coordinate (B) at (3.2,2.2);\n"
            "\\coordinate (M) at (0.8,2.2);\n"
            "\\draw[line width=1pt] (0,2.2)--(5.5,2.2) node[right] {Cao tốc Bắc};\n"
            "\\draw[line width=1pt] (0,0)--(5.5,0) node[right] {Cao tốc Nam};\n"
            "\\draw[line width=1pt] (0.8,-0.9)--(4.0,3.2) node[right] {Đường sắt};\n"
            "\\draw[line width=1pt, dashed] (B)--(M) node[above left] {Lối rẽ};\n"
            "\\fill (A) circle (1pt) node[below right] {$A$};\n"
            "\\fill (B) circle (1pt) node[below right] {$B$};\n"
            "\\end{tikzpicture}\n"
            "\\end{center}"
        )

        noidungcauhoi = (
            "Hai tuyến đường cao tốc chạy song song với nhau theo hướng Đông -- Tây. "
            "Một tuyến đường sắt cắt chéo qua hai tuyến cao tốc này lần lượt tại $A$ (tuyến phía Nam) và $B$ (tuyến phía Bắc), "
            "tạo với tuyến cao tốc phía Nam một góc nhọn bằng $%s^\\circ$. "
            "Tại giao điểm $B$, người ta mở một lối rẽ nhánh là tia phân giác của góc tù tạo bởi đường sắt và tuyến cao tốc phía Bắc. "
            "Tính số đo góc nhọn tạo bởi lối rẽ nhánh này với tuyến cao tốc phía Bắc (theo đơn vị độ).\n%s"
            % (g_nhon, hinh_ve)
        )

        loigiai = (
            "Vì hai tuyến đường cao tốc song song với nhau nên tại giao điểm $B$ với tuyến cao tốc phía Bắc, "
            "góc nhọn tạo bởi tuyến đường sắt và tuyến cao tốc phía Bắc bằng góc nhọn tại $A$ (hai góc đồng vị hoặc so le trong) và bằng $%s^\\circ$.\\\\*"
            "Góc tù tạo bởi tuyến đường sắt và tuyến cao tốc phía Bắc kề bù với góc nhọn $%s^\\circ$ này nên có số đo bằng:\\\\*"
            "$180^\\circ - %s^\\circ = %s^\\circ$.\\\\*"
            "Vì lối rẽ nhánh là tia phân giác của góc tù $%s^\\circ$ nên góc nhọn tạo bởi lối rẽ nhánh với tuyến cao tốc phía Bắc là:\\\\*"
            "$\\dfrac{%s^\\circ}{2} = %s^\\circ$.\\\\*"
            "Vậy góc cần tìm bằng $%s^\\circ$."
            % (g_nhon, g_nhon, g_nhon, g_tu, g_tu, g_tu, g_re, kq_str)
        )

        dapan = '\\shortans[0]{$%s$}\n' % (str(kq_str))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               str(dapan) +
               '\\loigiai{\n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
