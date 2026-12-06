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

def bt_dang17_p2_b1_c3_hh7(self):
    # Dạng 17 (Ứng dụng thực tế): Góc giao nhau tại ngã tư đường phố
    lisdang = ['1']
    dang = random.choice(lisdang)
    
    if dang == '1':
        goc_db = random.choice([45, 50, 55, 60, 65, 70, 75])
        goc_tb = 180 - goc_db
        nua_db = Decimal(str(goc_db)) / Decimal('2')
        str_nua_db = str(nua_db).replace('.', ',')
        if str_nua_db.endswith(',0'):
            str_nua_db = str_nua_db[:-2]
        str_nua_sai = str(nua_db + Decimal('5')).replace('.', ',')
        if str_nua_sai.endswith(',0'):
            str_nua_sai = str_nua_sai[:-2]
        tong_tu = 2 * goc_tb
        
        bang_tom_tat = (
            "\\begin{center}\n"
            "\\begin{tabular}{|c|c|}\n"
            "\\hline\n"
            "\\textbf{Hướng góc tại ngã tư} & \\textbf{Mối quan hệ với góc hướng Đông Bắc ($%s^\\circ$)} \\\\ \\hline\n"
            "Hướng Tây Nam & Góc đối đỉnh \\\\ \\hline\n"
            "Hướng Tây Bắc & Góc kề bù \\\\ \\hline\n"
            "Hướng Đông Nam & Góc kề bù \\\\ \\hline\n"
            "\\end{tabular}\n"
            "\\end{center}"
            % goc_db
        )
        
        noidungcauhoi = (
            "Hai con đường thẳng cắt nhau tại một ngã tư tạo thành bốn góc. Góc nhọn tạo bởi hai con đường ở hướng Đông Bắc có số đo là $%s^\\circ$ (xem bảng mô tả vị trí các góc).%s"
            % (goc_db, bang_tom_tat)
        )
        
        da_a_d = "\\True Góc ở hướng Tây Nam (đối diện qua tâm ngã tư) cũng có số đo là $%s^\\circ$" % goc_db
        da_a_s = "Góc ở hướng Tây Nam (đối diện qua tâm ngã tư) có số đo là $%s^\\circ$" % goc_tb
        lg_a = (
            "Góc ở hướng Tây Nam và góc ở hướng Đông Bắc là hai góc đối đỉnh qua tâm ngã tư nên chúng bằng nhau và cùng bằng $%s^\\circ$."
            % goc_db
        )
        
        da_b_d = "\\True Góc ở hướng Tây Bắc kề bù với góc hướng Đông Bắc nên có số đo là $%s^\\circ$" % goc_tb
        da_b_s = "Góc ở hướng Tây Bắc kề bù với góc hướng Đông Bắc nên có số đo là $%s^\\circ$" % goc_db
        lg_b = (
            "Vì hai góc ở hướng Tây Bắc và Đông Bắc kề bù nên tổng số đo bằng $180^\\circ$, suy ra góc ở hướng Tây Bắc bằng $180^\\circ - %s^\\circ = %s^\\circ$."
            % (goc_db, goc_tb)
        )
        
        da_c_d = "\\True Nếu kẻ một vạch sơn chia đôi góc ở hướng Đông Bắc để làm lối đi ưu tiên thì góc giữa vạch sơn và một bên lề đường của góc đó là $%s^\\circ$" % str_nua_db
        da_c_s = "Nếu kẻ một vạch sơn chia đôi góc ở hướng Đông Bắc để làm lối đi ưu tiên thì góc giữa vạch sơn và một bên lề đường của góc đó là $%s^\\circ$" % str_nua_sai
        lg_c = (
            "Vạch sơn chia đôi góc ở hướng Đông Bắc đóng vai trò là tia phân giác của góc $%s^\\circ$, nên góc giữa vạch sơn và một bên lề đường bằng $\\dfrac{%s^\\circ}{2} = %s^\\circ$."
            % (goc_db, goc_db, str_nua_db)
        )
        
        da_d_d = "\\True Tổng số đo của hai góc ở hướng Tây Bắc và Đông Nam bằng $%s^\\circ$" % tong_tu
        da_d_s = "Tổng số đo của hai góc ở hướng Tây Bắc và Đông Nam bằng $180^\\circ$"
        lg_d = (
            "Hai góc ở hướng Tây Bắc và Đông Nam là hai góc đối đỉnh và đều bằng $%s^\\circ$, nên tổng số đo của chúng là $%s^\\circ + %s^\\circ = %s^\\circ$."
            % (goc_tb, goc_tb, goc_tb, tong_tu)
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
