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

def bt_dang17_p3_b2_c2_ds7(self):
    # Dạng 17: Ứng dụng Thiết kế & Nội thất - Mua thảm trải sàn (có hình vẽ TikZ)
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        non_sq = [n for n in range(20, 65) if math.isqrt(n) ** 2 != n]
        s_phong = random.choice(non_sq)
        margin_int = random.choice([4, 5, 6, 8])
        margin_dec = Decimal(margin_int) / Decimal(10)
        canh_phong = Decimal(str(math.sqrt(s_phong)))
        canh_tham = canh_phong - Decimal(2) * margin_dec
        kq = canh_tham.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
        kq_str = str(kq).replace('.', ',')

        margin_str = str(margin_dec).replace('.', ',')
        two_margin_str = str(Decimal(2) * margin_dec).replace('.', ',')
        canh_phong_show = str(canh_phong.quantize(Decimal('0.0001'), rounding=ROUND_HALF_UP)).replace('.', ',')
        canh_tham_show = str(canh_tham.quantize(Decimal('0.0001'), rounding=ROUND_HALF_UP)).replace('.', ',')

        tikz_code = ('''\\begin{center}
\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
\\coordinate (A) at (0,0);
\\coordinate (B) at (3.2,0);
\\coordinate (C) at (3.2,3.2);
\\coordinate (D) at (0,3.2);
\\coordinate (E) at (0.5,0.5);
\\coordinate (F) at (2.7,0.5);
\\coordinate (G) at (2.7,2.7);
\\coordinate (H) at (0.5,2.7);
\\draw[line width=1pt] (A)--(B)--(C)--(D)--cycle;
\\draw[line width=1pt, dashed] (E)--(F)--(G)--(H)--cycle;
\\fill (A) circle (1pt);
\\fill (B) circle (1pt);
\\fill (C) circle (1pt);
\\fill (D) circle (1pt);
\\fill (E) circle (1pt);
\\fill (F) circle (1pt);
\\fill (G) circle (1pt);
\\fill (H) circle (1pt);
\\node at (1.6,1.6) {Thảm};
\\node[below] at (1.6,0) {Phòng khách $S = %s\\text{ m}^2$};
\\end{tikzpicture}
\\end{center}''' % s_phong)

        noidungcauhoi = ('''Bác Hùng có một phòng khách hình vuông diện tích $%s\\text{ m}^2$. Bác muốn trải một tấm thảm hình vuông ở giữa phòng sao cho mép thảm cách đều mỗi bức tường một khoảng $%s\\text{ m}$ (như hình minh họa). Tính độ dài cạnh của tấm thảm đó (làm tròn kết quả đến chữ số thập phân thứ hai, đơn vị: mét). %s'''
                         % (s_phong, margin_str, tikz_code))

        loigiai = ('''Độ dài cạnh của phòng khách hình vuông là: \\\\
        $a = \\sqrt{%s} \\approx %s\\text{ (m)}$. \\\\
        Vì mép thảm cách đều mỗi bức tường một khoảng $%s\\text{ m}$ nên độ dài cạnh của tấm thảm là: \\\\
        $%s - 2 \\cdot %s = %s - %s = %s\\text{ (m)}$. \\\\
        Làm tròn kết quả đến chữ số thập phân thứ hai, ta được độ dài cạnh của tấm thảm là $%s\\text{ m}$.'''
                   % (s_phong, canh_phong_show, margin_str,
                      canh_phong_show, margin_str, canh_phong_show, two_margin_str, canh_tham_show,
                      kq_str))

    # Đáp án
    dapan = '\n\\shortans[0]{$%s$}\n' % (str(kq_str))

    # Xuất câu hỏi trả lời ngắn
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + str(dapan) +
               '\\loigiai{\n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content
