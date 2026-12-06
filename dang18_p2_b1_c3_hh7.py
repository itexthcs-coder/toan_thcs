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

def bt_dang18_p2_b1_c3_hh7(self):
    # Dạng 18 (Ứng dụng thực tế): Góc tạo bởi kim đồng hồ và tia phân giác
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        gio = random.choice([2, 4])
        goc_nho = gio * 30
        so_giua = gio // 2
        goc_ke_bu = 180 - goc_nho
        so_doi_xung = 2 * gio
        
        hinh_ve = (
            "\\begin{center}\n"
            "\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
            "\\coordinate (O) at (0,0);\n"
            "\\draw[line width=1pt] (O) circle (2cm);\n"
            "\\fill (O) circle (1pt);\n"
            "\\foreach \\i in {1,...,12} {\n"
            "  \\node at ({90 - 30*\\i}:1.65cm) {$\\i$};\n"
            "}\n"
            "\\draw[line width=1pt, ->] (O)--(0,1.35);\n"
            "\\draw[line width=1pt, ->] (O)--({90 - 30*%s}:1.05cm);\n"
            "\\end{tikzpicture}\n"
            "\\end{center}"
            % gio
        )
        
        noidungcauhoi = (
            "Quan sát mặt một chiếc đồng hồ treo tường hình tròn có $12$ vạch số cách đều nhau. Xét thời điểm đúng $%s$ giờ chiều (kim giờ chỉ đúng số $%s$, kim phút chỉ đúng số $12$, như hình vẽ).%s"
            % (gio, gio, hinh_ve)
        )
        
        da_a_d = "\\True Góc nhỏ tạo bởi kim giờ và kim phút lúc $%s$ giờ đúng có số đo bằng $%s^\\circ$" % (gio, goc_nho)
        da_a_s = "Góc nhỏ tạo bởi kim giờ và kim phút lúc $%s$ giờ đúng có số đo bằng $%s^\\circ$" % (gio, goc_nho + 30)
        lg_a = (
            "Mặt đồng hồ chia thành $12$ khoảng bằng nhau nên mỗi khoảng giữa hai số liên tiếp ứng với góc $\\dfrac{360^\\circ}{12} = 30^\\circ$. Lúc $%s$ giờ đúng, kim giờ và kim phút cách nhau $%s$ khoảng nên góc tạo bởi chúng bằng $%s \\cdot 30^\\circ = %s^\\circ$."
            % (gio, gio, gio, goc_nho)
        )
        
        da_b_d = "\\True Tại thời điểm này, tia chỉ hướng số $%s$ trên mặt đồng hồ chính là tia phân giác của góc tạo bởi kim giờ và kim phút" % so_giua
        da_b_s = "Tại thời điểm này, tia chỉ hướng số $%s$ trên mặt đồng hồ chính là tia phân giác của góc tạo bởi kim giờ và kim phút" % (so_giua + 1)
        lg_b = (
            "Tia chỉ hướng số $%s$ nằm giữa kim phút (số $12$) và kim giờ (số $%s$), đồng thời tạo với mỗi kim một góc bằng $%s \\cdot 30^\\circ = %s^\\circ$, nên nó chính là tia phân giác của góc tạo bởi hai kim."
            % (so_giua, gio, so_giua, so_giua * 30)
        )
        
        da_c_d = "\\True Nếu vẽ tia đối của tia kim phút (tức là tia chỉ hướng số $6$), tia này tạo với kim giờ một góc bằng $%s^\\circ$" % goc_ke_bu
        da_c_s = "Nếu vẽ tia đối của tia kim phút (tức là tia chỉ hướng số $6$), tia này tạo với kim giờ một góc bằng $%s^\\circ$" % goc_nho
        lg_c = (
            "Tia chỉ hướng số $6$ và tia kim phút (số $12$) là hai tia đối nhau nên góc giữa tia chỉ hướng số $6$ và kim giờ kề bù với góc giữa kim phút và kim giờ, suy ra số đo bằng $180^\\circ - %s^\\circ = %s^\\circ$."
            % (goc_nho, goc_ke_bu)
        )
        
        da_d_d = "\\True Kim giờ lúc $%s$ giờ là tia phân giác của góc tạo bởi kim phút (lúc $12$ giờ) và tia chỉ hướng số $%s$" % (gio, so_doi_xung)
        da_d_s = "Kim giờ lúc $%s$ giờ là tia phân giác của góc tạo bởi kim phút (lúc $12$ giờ) và tia chỉ hướng số $6$" % gio
        lg_d = (
            "Kim giờ chỉ số $%s$ nằm giữa tia chỉ số $12$ và tia chỉ số $%s$, tạo với mỗi tia này một góc bằng $%s^\\circ$ nên kim giờ là tia phân giác của góc tạo bởi hai tia chỉ số $12$ và số $%s$."
            % (gio, so_doi_xung, goc_nho, so_doi_xung)
        )
        
        while True:
            chon_a = random.choice([da_a_d, da_a_s])
            chon_b = random.choice([da_b_d, da_b_s])
            chon_c = random.choice([da_c_d, da_c_s])
            chon_d = random.choice([da_d_d, da_d_s])
            if 1 <= sum("\\True" in x for x in [chon_a, chon_b, chon_c, chon_d]) <= 3:
                break

    content = (
        "\\begin{minipage}{\\textwidth}\n"
        "\\begin{ex}\n" +
        str(noidungcauhoi) + "\n"
        "\\choiceTFn\n"
        "{" + str(chon_a) + "}\n"
        "{" + str(chon_b) + "}\n"
        "{" + str(chon_c) + "}\n"
        "{" + str(chon_d) + "}\n"
        "\\loigiai{\n"
        "\\begin{enumEX}[a)]{1}\n"
        "\\item " + str(lg_a) + "\n"
        "\\item " + str(lg_b) + "\n"
        "\\item " + str(lg_c) + "\n"
        "\\item " + str(lg_d) + "\n"
        "\\end{enumEX}}\n"
        "\\end{ex}\n\\end{minipage}\n\n"
    )
    return content
