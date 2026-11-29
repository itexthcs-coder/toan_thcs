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
#from PyQt5.QtWebEngineWidgets import QWebEngineView
#from PyQt5.QtCore import QUrl
#from sympy import latex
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
# Bổ sung các widget và core cho Splash Screen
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


def bt_dang18_p4_b5_c9_hh8(self):
    # Dạng 18: Ứng dụng máy chiếu - Hình đồng dạng phối cảnh (Thực tế)
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        d_film = random.choice([10, 12, 15])
        k_zoom = random.choice([20, 25, 30])
        d_screen_cm = d_film * k_zoom
        d_screen_m = Decimal(d_screen_cm) / Decimal(100)
        d_screen_m_s = str(d_screen_m).replace('.', ',')

        w_film = Decimal('2.4')
        l_film = Decimal('3.6')
        w_screen_m = (w_film * k_zoom) / Decimal(100)
        l_screen_m = (l_film * k_zoom) / Decimal(100)
        w_film_s = str(w_film).replace('.', ',')
        l_film_s = str(l_film).replace('.', ',')
        w_screen_s = str(w_screen_m).replace('.', ',')
        l_screen_s = str(l_screen_m).replace('.', ',')
        area_ratio = k_zoom * k_zoom

        tikz_code = (
            '\\begin{center}\n'
            '\\begin{tikzpicture}[scale=0.8, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n'
            '\\coordinate (O) at (0,1.5);\n'
            '\\coordinate (A) at (1.5,2.2);\n'
            '\\coordinate (B) at (1.5,0.8);\n'
            '\\coordinate (A1) at (5,3.25);\n'
            '\\coordinate (B1) at (5,-0.25);\n'
            '\\draw[line width=1pt] (A)--(B) (A1)--(B1);\n'
            '\\draw[line width=1pt, dashed] (O)--(A1) (O)--(B1) (O)--(5,1.5);\n'
            '\\fill (O) circle (1pt) node[left] {$O$};\n'
            '\\fill (A) circle (1pt) node[above] {$A$};\n'
            '\\fill (B) circle (1pt) node[below] {$B$};\n'
            '\\fill (A1) circle (1pt) node[above right] {$A\\prime$};\n'
            '\\fill (B1) circle (1pt) node[below right] {$B\\prime$};\n'
            '\\end{tikzpicture}\n'
            '\\end{center}'
        )

        noidungcauhoi = (
            'Một máy chiếu đặt cách màn chiếu phẳng một khoảng $%s\\text{ m}$. Đèn chiếu được xem như một điểm sáng $O$ (tâm phối cảnh). '
            'Một tấm phim hình chữ nhật đặt song song với màn chiếu và cách đèn chiếu $%s\\text{ cm}$ có kích thước chiều rộng là $%s\\text{ cm}$ và chiều dài là $%s\\text{ cm}$.\\\n'
            'a) Hỏi hình ảnh thu được trên màn chiếu có kích thước chiều rộng và chiều dài là bao nhiêu mét?\\\n'
            'b) Diện tích hình ảnh trên màn chiếu gấp bao nhiêu lần diện tích tấm phim?\n%s'
            % (d_screen_m_s, d_film, w_film_s, l_film_s, tikz_code)
        )

        loigiai = (
            '\\begin{enumEX}[a)]{1}\n'
            '\\item Đổi $%s\\text{ m} = %s\\text{ cm}$.\\\n'
            'Vì tấm phim đặt song song với màn chiếu nên hình ảnh trên màn chiếu là hình đồng dạng phối cảnh (hình phóng to) của tấm phim với tâm phối cảnh là đèn chiếu $O$.\\\n'
            'Tỉ số đồng dạng của hình ảnh trên màn chiếu so với tấm phim là: $k = \\frac{%s}{%s} = %s$.\\\n'
            'Chiều rộng hình ảnh trên màn chiếu là: $%s \\cdot %s = %s\\text{ cm} = %s\\text{ m}$.\\\n'
            'Chiều dài hình ảnh trên màn chiếu là: $%s \\cdot %s = %s\\text{ cm} = %s\\text{ m}$.\n'
            '\\item Tỉ số diện tích của hai hình đồng dạng bằng bình phương tỉ số đồng dạng, nên diện tích hình ảnh trên màn chiếu gấp diện tích tấm phim số lần là:\\\n'
            '$k^2 = %s^2 = %s$ (lần).\n'
            '\\end{enumEX}'
            % (
                d_screen_m_s, d_screen_cm, d_screen_cm, d_film, k_zoom,
                w_film_s, k_zoom, str(w_film * k_zoom).replace('.', ','), w_screen_s,
                l_film_s, k_zoom, str(l_film * k_zoom).replace('.', ','), l_screen_s,
                k_zoom, area_ratio
            )
        )

    content = (
        '\\begin{minipage}{\\textwidth}\n'
        '\\begin{ex}\n' +
        str(noidungcauhoi) + '\n' +
        '\\loigiai{\n' + str(loigiai) + '}\n' +
        '\\end{ex}\n\\end{minipage}\n\n'
    )
    return content
